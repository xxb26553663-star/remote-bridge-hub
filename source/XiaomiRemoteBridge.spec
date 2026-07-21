# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from PyInstaller.utils.hooks import collect_all


source = Path(SPECPATH).resolve()
assets = source / "bridges" / "xiaomi" / "assets"
frida_gadget = assets / "frida-gadget-17.15.3-windows-x86_64.dll.xz"
remote_photo = assets / "xiaomi-bluetooth-remote-2-pro-front.png"

if not frida_gadget.is_file():
    raise SystemExit(
        "Missing verified Frida Gadget asset. Run scripts/fetch-third-party.ps1 first."
    )

if not remote_photo.is_file():
    raise SystemExit(
        "Missing Xiaomi RC003 front image asset."
    )

winrt_datas, winrt_binaries, winrt_hiddenimports = collect_all(
    "winrt", include_py_files=False
)

datas = [
    (str(frida_gadget), "bridges/xiaomi/assets"),
    (str(remote_photo), "bridges/xiaomi/assets"),
    *winrt_datas,
]

a = Analysis(
    [str(source / "standalone" / "xiaomi_main.py")],
    pathex=[str(source)],
    binaries=[*winrt_binaries],
    datas=datas,
    hiddenimports=[
        "pystray._win32",
        "PIL._tkinter_finder",
        "psutil._pswindows",
        "psutil._psutil_windows",
        "bridges.audio.audio_router",
        "bridges.xiaomi.atvv_live_bridge",
        "bridges.xiaomi.atvv_record",
        "bridges.xiaomi.xiaomi_settings",
        "bridges.xiaomi.hid_report_tap",
        "bridges.xiaomi.hid_tap_runtime",
        "bridges.xiaomi.hid_tap_injector",
        "bridges.raw_input_bridge",
        "numpy",
        "sounddevice",
        "winrt.windows.foundation",
        "winrt.windows.foundation.collections",
        "asyncio",
        "signal",
        "struct",
        *winrt_hiddenimports,
    ],
    excludes=[
        "bridges.t1",
        "bridges.hanvon",
        "bridges.native_audio",
        "licensing",
        "customer_license",
        "frida",
    ],
    noarchive=False,
    optimize=1,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="XiaomiRemoteBridge",
    console=False,
    debug=False,
    strip=False,
    upx=False,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="XiaomiRemoteBridge",
)
