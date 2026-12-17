# SPDX-License-Identifier: MIT
"""Check the native Windows wait observer with a mutex in a dedicated test process."""

import ctypes as ct
from ctypes import wintypes as win
import json
import os
from pathlib import Path
import queue
import subprocess
import sys
import threading

if len(sys.argv) != 2 or os.name != "nt":
    raise SystemExit("Usage on Windows: python check_windows_callback_wct.py CALLBACK_WCT_EXE")
if not __debug__:
    raise SystemExit("Run the acceptance check with Python assertions enabled.")
exe = Path(sys.argv[1]).resolve(strict=True)
kernel = ct.WinDLL("kernel32", use_last_error=True)
kernel.CreateMutexW.argtypes = [ct.c_void_p, win.BOOL, win.LPCWSTR]
kernel.CreateMutexW.restype = win.HANDLE
kernel.WaitForSingleObject.argtypes = [win.HANDLE, win.DWORD]
kernel.WaitForSingleObject.restype = win.DWORD
kernel.ReleaseMutex.argtypes = [win.HANDLE]
kernel.ReleaseMutex.restype = win.BOOL
kernel.CloseHandle.argtypes = [win.HANDLE]
kernel.CloseHandle.restype = win.BOOL
mutex = kernel.CreateMutexW(None, True, None)
assert mutex
ready = queue.Queue()
def block():
    ready.put(threading.get_native_id())
    if kernel.WaitForSingleObject(mutex, 15000) == 0:
        kernel.ReleaseMutex(mutex)
worker = threading.Thread(target=block, daemon=True)
worker.start()
pid = os.getpid()
def run(process, *args):
    return subprocess.run([exe, str(process), *map(str, args)], capture_output=True,
                          check=False, timeout=8, creationflags=subprocess.CREATE_NO_WINDOW)
try:
    thread = ready.get(timeout=5)
    selected = run(pid, 400, thread)
    assert selected.returncode == 0, selected.stderr.decode()
    targeted = json.loads(selected.stdout)
    assert targeted["mutexControlObserved"]
    assert targeted["targetThreadId"] == thread and targeted["processId"] == pid
    rows = targeted["samples"]
    assert rows and all(row[0] == thread for row in rows)
    assert any(row[3] == "blocked" for row in rows)
    old = run(pid, 1200)
    assert old.returncode == 0, old.stderr.decode()
    whole = json.loads(old.stdout)
    assert "targetThreadId" not in whole and whole["samples"]
    assert len({row[0] for row in whole["samples"]}) >= 2
    with subprocess.Popen([sys.executable, "-c", "import time; time.sleep(12)"],
                          creationflags=subprocess.CREATE_NO_WINDOW) as peer:
        try:
            foreign = run(peer.pid, 400, thread)
            assert foreign.returncode == 1 and not foreign.stdout and b"live thread" in foreign.stderr
        finally:
            peer.terminate()
    invalid = run(pid, 400, "0")
    assert invalid.returncode == 2 and not invalid.stdout
finally:
    kernel.ReleaseMutex(mutex)
    worker.join(5)
    kernel.CloseHandle(mutex)
assert not worker.is_alive()
stale = run(pid, 400, thread)
assert stale.returncode == 1 and not stale.stdout and b"live thread" in stale.stderr
print(json.dumps({"selectedQueries": len(rows), "observedBlocked": sum(row[3] == "blocked" for row in rows),
                  "processScopeQueries": len(whole["samples"]), "mismatchedProcessRefused": True,
                  "invalidThreadRefused": True, "exitedThreadRefused": True}))
