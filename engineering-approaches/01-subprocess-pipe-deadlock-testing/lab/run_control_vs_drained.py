#!/usr/bin/env python3
"""Control experiment: single-threaded stdout read hangs on 256KB stderr flood; dual-thread drain passes."""

import collections
import json
import queue
import subprocess
import sys
import threading
import time
from pathlib import Path

CHILD = Path(__file__).with_name("flood_stderr_child.py")
FLOOD_BYTES = 256 * 1024


def run_single_threaded_control(timeout_s: float = 2.0) -> dict:
    proc = subprocess.Popen(
        [sys.executable, str(CHILD), "--bytes", str(FLOOD_BYTES)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
    )
    t0 = time.monotonic()
    result_q: queue.Queue = queue.Queue()

    def _read_stdout_only() -> None:
        assert proc.stdout is not None
        line = proc.stdout.readline()
        result_q.put(line)

    assert proc.stdin is not None
    proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize"}) + "\n")
    proc.stdin.flush()

    reader = threading.Thread(target=_read_stdout_only, daemon=True)
    reader.start()
    try:
        line = result_q.get(timeout=timeout_s)
        elapsed = time.monotonic() - t0
        return {"mode": "single_threaded", "status": "PASSED", "elapsed_s": round(elapsed, 4), "line": line.strip()}
    except queue.Empty:
        elapsed = time.monotonic() - t0
        proc.kill()
        proc.wait(timeout=2.0)
        return {"mode": "single_threaded", "status": "DEADLOCK_TIMEOUT", "elapsed_s": round(elapsed, 4)}
    finally:
        for stream in (proc.stdin, proc.stdout, proc.stderr):
            if stream:
                stream.close()


def run_dual_thread_drained(timeout_s: float = 5.0) -> dict:
    proc = subprocess.Popen(
        [sys.executable, str(CHILD), "--bytes", str(FLOOD_BYTES)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
    )
    t0 = time.monotonic()
    stderr_ring: collections.deque[str] = collections.deque(maxlen=100)
    stdout_q: queue.Queue = queue.Queue()

    def _drain_stderr() -> None:
        assert proc.stderr is not None
        for line in iter(proc.stderr.readline, ""):
            if not line:
                break
            stderr_ring.append(line.rstrip())

    def _drain_stdout() -> None:
        assert proc.stdout is not None
        for line in iter(proc.stdout.readline, ""):
            if not line:
                break
            stdout_q.put(line.strip())

    threading.Thread(target=_drain_stderr, daemon=True).start()
    threading.Thread(target=_drain_stdout, daemon=True).start()

    assert proc.stdin is not None
    proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize"}) + "\n")
    proc.stdin.flush()

    line = stdout_q.get(timeout=timeout_s)
    elapsed = time.monotonic() - t0
    proc.wait(timeout=2.0)
    for stream in (proc.stdin, proc.stdout, proc.stderr):
        if stream:
            stream.close()
    return {
        "mode": "dual_thread_drained",
        "status": "PASSED",
        "elapsed_s": round(elapsed, 4),
        "stderr_lines": len(stderr_ring),
        "stderr_bytes_last_line": len(stderr_ring[-1]) if stderr_ring else 0,
        "response": json.loads(line),
    }


if __name__ == "__main__":
    print(json.dumps(run_single_threaded_control()))
    print(json.dumps(run_dual_thread_drained()))
