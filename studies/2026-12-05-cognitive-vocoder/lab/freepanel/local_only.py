#!/usr/bin/env python3
"""Run a program with Linux socket creation forbidden for it and all children."""
import ctypes
import errno
import os
import socket
import sys

def forbid_sockets():
    lib = ctypes.CDLL('libseccomp.so.2', use_errno=True)
    lib.seccomp_init.argtypes = [ctypes.c_uint32]
    lib.seccomp_init.restype = ctypes.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    lib.seccomp_syscall_resolve_name.restype = ctypes.c_int
    lib.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
    lib.seccomp_load.argtypes = [ctypes.c_void_p]
    lib.seccomp_release.argtypes = [ctypes.c_void_p]
    ctx = lib.seccomp_init(0x7FFF0000)  # SCMP_ACT_ALLOW
    if not ctx:
        raise RuntimeError('cannot create seccomp filter')
    try:
        for name in (b'socket', b'socketpair', b'connect', b'io_uring_setup'):
            number = lib.seccomp_syscall_resolve_name(name)
            if number < 0 or lib.seccomp_rule_add(ctx, 0x00050000 | errno.EPERM, number, 0) != 0:
                raise RuntimeError(f'cannot deny syscall {name!r}')
        if lib.seccomp_load(ctx) != 0:
            raise RuntimeError('cannot load seccomp filter')
    finally:
        lib.seccomp_release(ctx)
    try:
        with socket.socket():
            pass
    except OSError as exc:
        if exc.errno == errno.EPERM:
            print('Local-only seccomp: socket() denied (EPERM)', file=sys.stderr, flush=True)
            return
        raise
    raise RuntimeError('socket probe unexpectedly succeeded')

if __name__ == '__main__':
    forbid_sockets()
    os.execv(sys.argv[1], sys.argv[1:])
