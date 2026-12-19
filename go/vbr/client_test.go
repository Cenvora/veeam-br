package vbr_test

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"net/http"
	"net/http/httptest"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"testing"

	"github.com/Cenvora/veeam-br/go/vbr"
)

type mock struct {
	*httptest.Server
	logouts atomic.Int32
}

func newMock(t *testing.T) *mock {
	m := &mock{}
	jobs := make([]map[string]string, 5)
	for i := range jobs {
		jobs[i] = map[string]string{"id": fmt.Sprintf("j%d", i), "name": fmt.Sprintf("job %d", i)}
	}
	send := func(w http.ResponseWriter, status int, v any) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(status)
		_ = json.NewEncoder(w).Encode(v)
	}
	mux := http.NewServeMux()
	mux.HandleFunc("POST /api/oauth2/token", func(w http.ResponseWriter, r *http.Request) {
		send(w, 200, map[string]any{"access_token": "t1", "refresh_token": "r1", "expires_in": 3600})
	})
	mux.HandleFunc("POST /api/oauth2/logout", func(w http.ResponseWriter, r *http.Request) {
		m.logouts.Add(1)
		w.WriteHeader(204)
	})
	mux.HandleFunc("GET /api/v1/jobs", func(w http.ResponseWriter, r *http.Request) {
		skip, _ := strconv.Atoi(r.URL.Query().Get("skip"))
		end := min(skip+2, len(jobs)) // server caps pages at 2
		send(w, 200, map[string]any{"data": jobs[skip:end], "pagination": map[string]int{"total": len(jobs), "count": end - skip, "skip": skip}})
	})
	for _, v := range []string{"1.2-rev1", "1.3-rev1"} {
		mux.HandleFunc("GET /swagger/v"+v+"/swagger.json", func(w http.ResponseWriter, r *http.Request) {
			send(w, 200, map[string]any{})
		})
	}
	mux.HandleFunc("GET /api/v1/jobs/{id}", func(w http.ResponseWriter, r *http.Request) {
		if r.PathValue("id") == "revoked" {
			send(w, 401, map[string]string{"errorCode": "Unauthorized", "message": "session revoked"})
			return
		}
		if r.Header.Get("x-api-version") == "" || r.Header.Get("Authorization") != "Bearer t1" {
			send(w, 400, map[string]string{"errorCode": "BadRequest", "message": "missing headers"})
			return
		}
		for _, j := range jobs {
			if j["id"] == r.PathValue("id") {
				send(w, 200, j)
				return
			}
		}
		send(w, 404, map[string]string{"errorCode": "NotFound", "message": "job " + r.PathValue("id") + " not found"})
	})
	mux.HandleFunc("POST /api/v1/jobs", func(w http.ResponseWriter, r *http.Request) {
		var body map[string]any
		_ = json.NewDecoder(r.Body).Decode(&body)
		body["id"] = "new"
		send(w, 201, body)
	})
	m.Server = httptest.NewServer(mux)
	t.Cleanup(m.Close)
	return m
}

func connect(t *testing.T, m *mock, version string) *vbr.Client {
	t.Helper()
	c, err := vbr.Connect(context.Background(), vbr.Config{BaseURL: m.URL, Username: "svc", Password: "pw", APIVersion: version})
	if err != nil {
		t.Fatalf("connect: %v", err)
	}
	return c
}

func TestVersion(t *testing.T) {
	core, versions, err := vbr.Version()
	if err != nil {
		t.Fatal(err)
	}
	if core == "" || versions[len(versions)-1] != vbr.KnownVersions[len(vbr.KnownVersions)-1] {
		t.Fatalf("core %q versions %v", core, versions)
	}
}

func TestCallInto(t *testing.T) {
	m := newMock(t)
	c := connect(t, m, "1.3-rev3")
	if c.APIVersion() != "1.3-rev3" {
		t.Fatalf("api version %q", c.APIVersion())
	}
	var job struct{ ID, Name string }
	if err := c.CallInto(context.Background(), vbr.OpGetJob, vbr.Params{"id": "j3"}, nil, &job); err != nil {
		t.Fatal(err)
	}
	if job.ID != "j3" || job.Name != "job 3" {
		t.Fatalf("job %+v", job)
	}
}

func TestCallAllFollowsPages(t *testing.T) {
	c := connect(t, newMock(t), "1.3-rev3")
	items, err := c.CallAll(context.Background(), vbr.OpGetAllJobs, nil)
	if err != nil {
		t.Fatal(err)
	}
	if len(items) != 5 || !strings.Contains(string(items[4]), `"j4"`) {
		t.Fatalf("items %s", items)
	}
}

func TestBody(t *testing.T) {
	c := connect(t, newMock(t), "1.3-rev3")
	raw, err := c.Call(context.Background(), vbr.OpCreateJob, nil, map[string]string{"name": "nightly"})
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(string(raw), `"id":"new"`) {
		t.Fatalf("got %s", raw)
	}
}

func TestErrors(t *testing.T) {
	c := connect(t, newMock(t), "1.3-rev1")
	ctx := context.Background()
	var e *vbr.Error

	_, err := c.Call(ctx, vbr.OpGetJob, vbr.Params{"id": "nope"}, nil)
	if !errors.As(err, &e) || e.Kind != "api" || e.Status != 404 || e.Code != "NotFound" {
		t.Fatalf("api error: %#v", err)
	}
	_, err = c.Call(ctx, vbr.OpGetAllJobs, vbr.Params{"repositoryIdFilter": "r"}, nil)
	if !errors.As(err, &e) || e.Kind != "not_in_version" {
		t.Fatalf("not in version: %#v", err)
	}
	_, err = c.Call(ctx, vbr.OpGetJob, nil, nil)
	if !errors.As(err, &e) || e.Kind != "argument" {
		t.Fatalf("missing arg: %#v", err)
	}
}

func TestConcurrentAndLogout(t *testing.T) {
	m := newMock(t)
	c := connect(t, m, "1.3-rev3")
	var wg sync.WaitGroup
	for i := range 50 {
		wg.Go(func() {
			if _, err := c.Call(context.Background(), vbr.OpGetJob, vbr.Params{"id": fmt.Sprintf("j%d", i%5)}, nil); err != nil {
				t.Error(err)
			}
		})
	}
	wg.Wait()
	if err := c.Logout(context.Background()); err != nil {
		t.Fatal(err)
	}
	if m.logouts.Load() != 1 {
		t.Fatal("logout not sent")
	}
	var e *vbr.Error
	if _, err := c.Call(context.Background(), vbr.OpGetJob, vbr.Params{"id": "j0"}, nil); !errors.As(err, &e) || e.Kind != "argument" {
		t.Fatalf("call after logout: %v", err)
	}
}

func TestSupports(t *testing.T) {
	for _, c := range []struct {
		version, op, param string
		want               bool
	}{
		{"1.3-rev2", "apply_backup_layout", "disk_management_session_id", true},
		{"1.3-rev1", "apply_backup_layout", "disk_management_session_id", false},
		{"1.3-rev9", "apply_backup_layout", "", true},
		{"1.3-rev9", "browse_entra_id_tenant_restore_sessions", "", false},
	} {
		got, err := vbr.Supports(c.version, c.op, c.param)
		if err != nil || got != c.want {
			t.Errorf("Supports(%q, %q, %q) = %v, %v; want %v", c.version, c.op, c.param, got, err, c.want)
		}
	}
}

func TestRedirectsRefusedByDefault(t *testing.T) {
	var hits atomic.Int32
	target := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		hits.Add(1)
		_, _ = w.Write([]byte(`{"access_token":"t1","expires_in":3600}`))
	}))
	defer target.Close()
	front := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		http.Redirect(w, r, target.URL+"/api/oauth2/token", http.StatusFound)
	}))
	defer front.Close()
	_, err := vbr.Connect(context.Background(), vbr.Config{BaseURL: front.URL, Username: "svc", Password: "pw", APIVersion: "1.3-rev1"})
	var e *vbr.Error
	if !errors.As(err, &e) || e.Status != http.StatusFound {
		t.Fatalf("want the 302 reported as an error, got %#v", err)
	}
	if hits.Load() != 0 {
		t.Fatalf("redirect target was requested %d times", hits.Load())
	}
}

func TestMaxResponseBytes(t *testing.T) {
	mux := http.NewServeMux()
	mux.HandleFunc("POST /api/oauth2/token", func(w http.ResponseWriter, r *http.Request) {
		_, _ = w.Write([]byte(`{"access_token":"t1","refresh_token":"r1","expires_in":3600}`))
	})
	mux.HandleFunc("GET /api/v1/jobs/{id}", func(w http.ResponseWriter, r *http.Request) {
		_, _ = w.Write([]byte(`{"id":"j1","pad":"` + strings.Repeat("x", 4096) + `"}`))
	})
	srv := httptest.NewServer(mux)
	defer srv.Close()
	call := func(max int64) error {
		c, err := vbr.Connect(context.Background(), vbr.Config{BaseURL: srv.URL, Username: "svc", Password: "pw", APIVersion: "1.3-rev1", MaxResponseBytes: max})
		if err != nil {
			t.Fatal(err)
		}
		_, err = c.Call(context.Background(), vbr.OpGetJob, vbr.Params{"id": "j1"}, nil)
		return err
	}
	var e *vbr.Error
	if err := call(1024); !errors.As(err, &e) || e.Kind != "transport" || !strings.Contains(e.Message, "limit") {
		t.Fatalf("over the cap: %#v", err)
	}
	if err := call(0); err != nil {
		t.Fatalf("default cap should allow 4 KiB: %v", err)
	}
	if err := call(-1); err != nil {
		t.Fatalf("negative means unlimited: %v", err)
	}
}
