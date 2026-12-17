package vbr_test

import (
	"context"
	"errors"
	"net/http"
	"net/http/httptest"
	"net/url"
	"strconv"
	"testing"
	"time"

	"github.com/Cenvora/veeam-br/go/vbr"
)

func TestDetectAPIVersion(t *testing.T) {
	m := newMock(t)
	ctx := context.Background()
	v, err := vbr.DetectAPIVersion(ctx, m.URL, vbr.ProbeOptions{})
	if err != nil || v != "1.3-rev1" {
		t.Fatalf("got %q, %v", v, err)
	}
	v, err = vbr.DetectAPIVersion(ctx, "http://127.0.0.1:9", vbr.ProbeOptions{Timeout: 2 * time.Second})
	if err != nil || v != "" {
		t.Fatalf("closed port: got %q, %v", v, err)
	}
	var e *vbr.Error
	if _, err := vbr.DetectAPIVersion(ctx, "ftp://vbr", vbr.ProbeOptions{}); !errors.As(err, &e) || e.Kind != "argument" {
		t.Fatalf("ftp: %v", err)
	}
}

func TestDetectRESTAPI(t *testing.T) {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /swagger/v1.3-rev0/swagger.json", func(w http.ResponseWriter, r *http.Request) {})
	srv := httptest.NewTLSServer(mux)
	t.Cleanup(srv.Close)
	u, _ := url.Parse(srv.URL)
	port, _ := strconv.Atoi(u.Port())

	ctx := context.Background()
	opts := vbr.ProbeOptions{InsecureSkipVerify: true, Timeout: 2 * time.Second}
	ep, err := vbr.DetectRESTAPI(ctx, u.Hostname(), []int{9, port}, opts)
	if err != nil || ep == nil || ep.Port != port || ep.APIVersion != "1.3-rev0" {
		t.Fatalf("got %+v, %v", ep, err)
	}
	ep, err = vbr.DetectRESTAPI(ctx, "127.0.0.1", []int{9}, opts)
	if err != nil || ep != nil {
		t.Fatalf("closed port: got %+v, %v", ep, err)
	}
	var e *vbr.Error
	if _, err := vbr.DetectRESTAPI(ctx, "vbr/x", nil, opts); !errors.As(err, &e) || e.Kind != "argument" {
		t.Fatalf("bad host: %v", err)
	}
}

func TestSecond401IsSessionError(t *testing.T) {
	m := newMock(t)
	c := connect(t, m, "1.3-rev3")
	var e *vbr.Error
	_, err := c.Call(context.Background(), vbr.OpGetJob, vbr.Params{"id": "revoked"}, nil)
	if !errors.As(err, &e) || e.Kind != "session" || e.Status != 401 {
		t.Fatalf("got %v", err)
	}
}
