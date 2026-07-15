#!/usr/bin/env python3
"""Headless Hanvon bridge role used by Remote Bridge Hub."""

from __future__ import annotations

import ctypes
import signal
import threading
import time

from . import hanvon_pen_app as app


def main(argv: list[str] | None = None) -> int:
    if argv:
        raise ValueError(f"汉王桥接角色不接受参数: {' '.join(argv)}")
    mutex = ctypes.windll.kernel32.CreateMutexW(
        None, False, "Global\\RemoteBridgeHubHanvon"
    )
    if ctypes.windll.kernel32.GetLastError() == 183:
        return 0

    app.core.CONFIG = app.CONFIG_PATH
    config = app.load_app_config()
    engine = app.BridgeEngine(config)
    stop_event = threading.Event()

    def stop(_signum=None, _frame=None):
        stop_event.set()

    for name in ("SIGINT", "SIGTERM"):
        signum = getattr(signal, name, None)
        if signum is not None:
            try:
                signal.signal(signum, stop)
            except (ValueError, OSError):
                pass

    app.app_log("headless role started by Remote Bridge Hub")
    engine.start()
    try:
        while not stop_event.wait(0.5):
            pass
    finally:
        engine.stop()
        time.sleep(0.5)
        app.app_log("headless role stopped")
        ctypes.windll.kernel32.CloseHandle(mutex)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
