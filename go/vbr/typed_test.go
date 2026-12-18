package vbr_test

import (
	"context"
	"encoding/json"
	"errors"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"

	"github.com/Cenvora/veeam-br/go/vbr"
	"github.com/Cenvora/veeam-br/go/vbr/models"
)

func ptr[T any](v T) *T { return &v }

func TestTypedGet(t *testing.T) {
	c := connect(t, newMock(t), "1.3-rev3")
	job, err := c.GetJob(context.Background(), "j3")
	if err != nil {
		t.Fatal(err)
	}
	if job.ID == nil || *job.ID != "j3" || job.Name == nil || *job.Name != "job 3" || job.Type != nil {
		t.Fatalf("job %+v", job)
	}
	var apiErr *vbr.Error
	if _, err := c.GetJob(context.Background(), "nope"); !errors.As(err, &apiErr) || apiErr.Status != 404 {
		t.Fatalf("want a 404 *vbr.Error, got %v", err)
	}
}

func TestTypedAllAndPage(t *testing.T) {
	c := connect(t, newMock(t), "1.3-rev3")
	jobs, err := c.GetAllJobsAll(context.Background(), &vbr.GetAllJobsParams{Limit: ptr(int64(1))})
	if err != nil {
		t.Fatal(err)
	}
	if len(jobs) != 5 || *jobs[4].ID != "j4" {
		t.Fatalf("jobs %+v", jobs)
	}
	page, err := c.GetAllJobs(context.Background(), &vbr.GetAllJobsParams{Skip: ptr(int64(2))})
	if err != nil {
		t.Fatal(err)
	}
	if len(page.Data) != 2 || *page.Data[0].ID != "j2" || page.Pagination == nil || *page.Pagination.Total != 5 {
		t.Fatalf("page %+v", page)
	}
}

func TestTypedBody(t *testing.T) {
	c := connect(t, newMock(t), "1.3-rev3")
	job, err := c.CreateJob(context.Background(), &models.JobSpec{Name: ptr("nightly"), Type: ptr(models.EJobTypeBackup)})
	if err != nil {
		t.Fatal(err)
	}
	if *job.ID != "new" || *job.Name != "nightly" || *job.Type != models.EJobTypeBackup {
		t.Fatalf("job %+v", job)
	}
}

// A server that strays from the spec: a number where a string belongs, an enum
// value the spec does not list, a timestamp without a zone and one that is not a
// timestamp at all. Everything else must still decode.
func TestTypedToleratesSpecDrift(t *testing.T) {
	mux := http.NewServeMux()
	mux.HandleFunc("POST /api/oauth2/token", func(w http.ResponseWriter, r *http.Request) {
		_ = json.NewEncoder(w).Encode(map[string]any{"access_token": "t1", "refresh_token": "r1", "expires_in": 3600})
	})
	mux.HandleFunc("GET /api/v1/jobs/{id}", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"id":"j1","name":42,"type":"FutureJobType","isDisabled":true,"extra":{"a":1}}`))
	})
	mux.HandleFunc("GET /api/v1/sessions/{id}", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"id":"s1","creationTime":"2026-01-02T03:04:05.123","endTime":"soon"}`))
	})
	srv := httptest.NewServer(mux)
	t.Cleanup(srv.Close)

	var mismatches []string
	c, err := vbr.Connect(context.Background(), vbr.Config{
		BaseURL: srv.URL, Username: "svc", Password: "pw", APIVersion: "1.3-rev3",
		OnSpecMismatch: func(op string, err error) { mismatches = append(mismatches, op+": "+err.Error()) },
	})
	if err != nil {
		t.Fatal(err)
	}
	job, err := c.GetJob(context.Background(), "j1")
	if err != nil {
		t.Fatal(err)
	}
	if *job.ID != "j1" || (job.Name != nil && *job.Name != "") || *job.Type != "FutureJobType" || !*job.IsDisabled {
		t.Fatalf("job %+v", job)
	}
	if len(mismatches) != 1 {
		t.Fatalf("mismatches %v", mismatches)
	}

	s, err := c.GetSession(context.Background(), "s1")
	if err != nil {
		t.Fatal(err)
	}
	want := time.Date(2026, 1, 2, 3, 4, 5, 123e6, time.UTC)
	if !s.CreationTime.Equal(want) || !s.EndTime.IsZero() || s.EndTime.Raw != "soon" {
		t.Fatalf("times %v %+v", s.CreationTime, s.EndTime)
	}
	out, _ := json.Marshal(s.EndTime)
	if string(out) != `"soon"` {
		t.Fatalf("round trip %s", out)
	}
	if len(mismatches) != 1 {
		t.Fatalf("time parsing must not report mismatches: %v", mismatches)
	}
}
