#!/usr/bin/env python3
"""Ask Gala to blur the X11 background behind Qt windows.

Gala 8.6 (and Mutter-derived shells) read the X11 `_MUTTER_HINTS` property and
accept `blur=left,right,top,bottom,clip_radius`.  Kvantum's own blur request is
KDE/KWin-specific, so on Pantheon this is the bridge that makes translucent Qt
windows/menus actually frosted.

Only X11/XWayland windows can be handled this way; native Wayland Qt windows
have no equivalent request unless a Wayland plugin is used.
"""
from __future__ import annotations

import ctypes
import ctypes.util
import os
import signal
import struct
import sys
import time

BLUR_HINT = "blur=0,0,0,0,12"
SCAN_INTERVAL = 0.8
MAX_DEPTH = 3

lib = ctypes.CDLL(ctypes.util.find_library("X11"))

lib.XOpenDisplay.restype = ctypes.c_void_p
lib.XOpenDisplay.argtypes = [ctypes.c_char_p]
lib.XDefaultRootWindow.restype = ctypes.c_ulong
lib.XDefaultRootWindow.argtypes = [ctypes.c_void_p]
lib.XInternAtom.restype = ctypes.c_ulong
lib.XInternAtom.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
lib.XQueryTree.restype = ctypes.c_int
lib.XQueryTree.argtypes = [
    ctypes.c_void_p, ctypes.c_ulong,
    ctypes.POINTER(ctypes.c_ulong), ctypes.POINTER(ctypes.c_ulong),
    ctypes.POINTER(ctypes.POINTER(ctypes.c_ulong)), ctypes.POINTER(ctypes.c_uint),
]
lib.XGetWindowProperty.restype = ctypes.c_int
lib.XGetWindowProperty.argtypes = [
    ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_long, ctypes.c_long,
    ctypes.c_int, ctypes.c_ulong,
    ctypes.POINTER(ctypes.c_ulong), ctypes.POINTER(ctypes.c_int),
    ctypes.POINTER(ctypes.c_ulong), ctypes.POINTER(ctypes.c_ulong),
    ctypes.POINTER(ctypes.POINTER(ctypes.c_ubyte)),
]
lib.XChangeProperty.restype = ctypes.c_int
lib.XChangeProperty.argtypes = [
    ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong,
    ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_ubyte), ctypes.c_int,
]
lib.XDeleteProperty.restype = ctypes.c_int
lib.XDeleteProperty.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong]
lib.XFree.restype = ctypes.c_int
lib.XFree.argtypes = [ctypes.c_void_p]
lib.XFlush.restype = ctypes.c_int
lib.XFlush.argtypes = [ctypes.c_void_p]
lib.XSync.restype = ctypes.c_int
lib.XSync.argtypes = [ctypes.c_void_p, ctypes.c_int]

# Ignore BadWindow races; windows disappear while we scan.
ErrorHandler = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)
@ErrorHandler
def _ignore_error(_display, _event):
    return 0
lib.XSetErrorHandler.restype = ctypes.c_void_p
lib.XSetErrorHandler.argtypes = [ErrorHandler]
lib.XSetErrorHandler(_ignore_error)


class X:
    def __init__(self):
        self.dpy = lib.XOpenDisplay(None)
        if not self.dpy:
            raise SystemExit("cannot open X display (is DISPLAY set?)")
        self.root = lib.XDefaultRootWindow(self.dpy)
        self.atom_pid = lib.XInternAtom(self.dpy, b"_NET_WM_PID", False)
        self.atom_hints = lib.XInternAtom(self.dpy, b"_MUTTER_HINTS", False)
        self.atom_class = lib.XInternAtom(self.dpy, b"WM_CLASS", False)
        self.atom_string = lib.XInternAtom(self.dpy, b"STRING", False)
        self.atom_cardinal = lib.XInternAtom(self.dpy, b"CARDINAL", False)

    def get(self, win, atom, req_type):
        actual_type = ctypes.c_ulong()
        actual_format = ctypes.c_int()
        nitems = ctypes.c_ulong()
        bytes_after = ctypes.c_ulong()
        prop = ctypes.POINTER(ctypes.c_ubyte)()
        status = lib.XGetWindowProperty(
            self.dpy, win, atom, 0, 1024, False, req_type,
            ctypes.byref(actual_type), ctypes.byref(actual_format),
            ctypes.byref(nitems), ctypes.byref(bytes_after), ctypes.byref(prop),
        )
        if status != 0 or not prop:
            return b""
        try:
            size = nitems.value * (actual_format.value // 8)
            return ctypes.string_at(prop, size)
        finally:
            lib.XFree(prop)

    def children(self, win, depth=0, out=None):
        if out is None:
            out = []
        root = ctypes.c_ulong()
        parent = ctypes.c_ulong()
        children = ctypes.POINTER(ctypes.c_ulong)()
        nchildren = ctypes.c_uint()
        if lib.XQueryTree(self.dpy, win, ctypes.byref(root), ctypes.byref(parent),
                          ctypes.byref(children), ctypes.byref(nchildren)):
            try:
                for i in range(nchildren.value):
                    child = children[i]
                    out.append(child)
                    if depth < MAX_DEPTH:
                        self.children(child, depth + 1, out)
            finally:
                if children:
                    lib.XFree(children)
        return out

    def pid(self, win):
        data = self.get(win, self.atom_pid, self.atom_cardinal)
        if len(data) >= 4:
            return struct.unpack("<I", data[:4])[0]
        return 0

    def wm_class(self, win):
        data = self.get(win, self.atom_class, self.atom_string)
        if not data:
            return ""
        parts = [p.decode("utf-8", "replace") for p in data.split(b"\0") if p]
        return parts[-1] if parts else ""

    def hints(self, win):
        data = self.get(win, self.atom_hints, self.atom_string)
        return data.decode("utf-8", "replace") if data else ""

    def set_hints(self, win, value):
        data = value.encode("utf-8")
        buf = (ctypes.c_ubyte * len(data)).from_buffer_copy(data)
        lib.XChangeProperty(self.dpy, win, self.atom_hints, self.atom_string,
                            8, 0, buf, len(data))  # PropModeReplace = 0

    def delete_hints(self, win):
        lib.XDeleteProperty(self.dpy, win, self.atom_hints)

    def flush(self):
        lib.XFlush(self.dpy)


QT_MARKERS = ("libQt6", "libQt5", "libKF6", "libKF5")

_qt_cache: dict[int, bool] = {}


def is_qt_pid(pid: int) -> bool:
    if pid <= 0:
        return False
    cached = _qt_cache.get(pid)
    if cached is not None:
        return cached
    try:
        with open(f"/proc/{pid}/maps", "r", encoding="utf-8", errors="ignore") as fh:
            maps = fh.read()
        result = any(marker in maps for marker in QT_MARKERS)
    except OSError:
        result = False
    _qt_cache[pid] = result
    return result


def scan(x: X, verbose: bool = False) -> int:
    windows = x.children(x.root)
    qt_classes: set[str] = set()
    info = []
    for win in windows:
        pid = x.pid(win)
        cls = x.wm_class(win)
        qt = is_qt_pid(pid)
        if qt and cls:
            qt_classes.add(cls)
        info.append((win, pid, cls, qt))

    changed = 0
    for win, pid, cls, qt in info:
        if not qt and cls not in qt_classes:
            continue
        hints = x.hints(win)
        if "blur=" in hints:
            continue
        value = BLUR_HINT if not hints.strip() else hints.rstrip(":") + ":" + BLUR_HINT
        x.set_hints(win, value)
        changed += 1
        if verbose:
            print(f"blur hint: {hex(win)} pid={pid} class={cls}", flush=True)
    if changed:
        x.flush()
    return changed


def clear(x: X) -> int:
    windows = x.children(x.root)
    qt_classes: set[str] = set()
    info = []
    for win in windows:
        pid = x.pid(win)
        cls = x.wm_class(win)
        qt = is_qt_pid(pid)
        if qt and cls:
            qt_classes.add(cls)
        info.append((win, pid, cls, qt))
    removed = 0
    for win, pid, cls, qt in info:
        if not qt and cls not in qt_classes:
            continue
        hints = x.hints(win)
        if "blur=" not in hints:
            continue
        parts = [p for p in hints.split(":") if p and not p.startswith("blur=")]
        if parts:
            x.set_hints(win, ":".join(parts))
        else:
            x.delete_hints(win)
        removed += 1
    if removed:
        x.flush()
    return removed


def main(argv):
    verbose = "-v" in argv or "--verbose" in argv
    clear_mode = "--clear" in argv
    if not os.environ.get("DISPLAY"):
        raise SystemExit("DISPLAY is not set; Gala blur needs X11/XWayland windows")
    try:
        x = X()
    except SystemExit as exc:
        raise SystemExit(str(exc))

    if clear_mode:
        n = clear(x)
        print(f"cleared {n} blur hint(s)")
        return 0

    running = True
    def stop(_sig, _frame):
        nonlocal running
        running = False
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)

    print(f"EasySur-Qt blur daemon on DISPLAY={os.environ.get('DISPLAY')} (interval {SCAN_INTERVAL}s)", flush=True)
    while running:
        try:
            scan(x, verbose)
        except Exception as exc:  # noqa: BLE001 - keep the daemon alive
            print(f"blur scan error: {exc}", file=sys.stderr, flush=True)
        time.sleep(SCAN_INTERVAL)
    print("EasySur-Qt blur daemon stopped", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
