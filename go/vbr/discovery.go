package vbr

import (
	"context"
	"time"
)

// DefaultPorts are probed by DetectRESTAPI when none are given: VBR 12.3+
// serves REST on 443, and 9419 is the legacy port.
var DefaultPorts = []int{443, 9419}

// ProbeOptions controls the discovery probes.
type ProbeOptions struct {
	InsecureSkipVerify bool          // skip TLS certificate checks
	CAPEM              string        // extra PEM CA certificate(s) to trust
	Timeout            time.Duration // per probe; zero means 8s
}

// Endpoint is where the REST API answered.
type Endpoint struct {
	Port       int    `json:"port"`
	APIVersion string `json:"api_version"` // newest version served on that port
}

func (o ProbeOptions) encode() (string, error) {
	timeout := o.Timeout
	if timeout == 0 {
		timeout = 8 * time.Second
	}
	m := map[string]any{"verify_tls": !o.InsecureSkipVerify, "timeout_secs": timeout.Seconds()}
	if o.CAPEM != "" {
		m["ca_pem"] = o.CAPEM
	}
	return encode(m)
}

// DetectAPIVersion returns the newest API version baseURL serves, or "" when
// nothing answers. It errors only for bad arguments.
func DetectAPIVersion(ctx context.Context, baseURL string, opts ProbeOptions) (string, error) {
	if err := load(); err != nil {
		return "", err
	}
	if err := ctx.Err(); err != nil {
		return "", err
	}
	o, err := opts.encode()
	if err != nil {
		return "", err
	}
	var v *string
	if err := take(lib.detectVer(baseURL, o), &v); err != nil || v == nil {
		return "", err
	}
	return *v, nil
}

// DetectRESTAPI probes ports on host at once (DefaultPorts when nil) and
// returns the earliest port that answers, or nil when none does.
func DetectRESTAPI(ctx context.Context, host string, ports []int, opts ProbeOptions) (*Endpoint, error) {
	if err := load(); err != nil {
		return nil, err
	}
	if err := ctx.Err(); err != nil {
		return nil, err
	}
	o, err := opts.encode()
	if err != nil {
		return nil, err
	}
	p, err := encode(ports)
	if err != nil {
		return nil, err
	}
	var ep *Endpoint
	if err := take(lib.detectREST(host, p, o), &ep); err != nil {
		return nil, err
	}
	return ep, nil
}
