//go:build windows

package vbr

import "syscall"

const defaultLibName = "veeam_br.dll"

func openLibrary(path string) (uintptr, error) {
	h, err := syscall.LoadLibrary(path)
	return uintptr(h), err
}
