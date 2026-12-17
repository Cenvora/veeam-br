//go:build darwin || linux || freebsd

package vbr

import (
	"runtime"

	"github.com/ebitengine/purego"
)

var defaultLibName = map[bool]string{true: "libveeam_br.dylib", false: "libveeam_br.so"}[runtime.GOOS == "darwin"]

func openLibrary(path string) (uintptr, error) {
	return purego.Dlopen(path, purego.RTLD_NOW|purego.RTLD_GLOBAL)
}
