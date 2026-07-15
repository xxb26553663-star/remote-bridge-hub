# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path

from PyInstaller.utils.hooks import collect_all


source = Path(SPEC).resolve().parent

# Python/WinRT is split across several projection distributions. Collect its
# package modules and native projections, but never ship Python source as data.
winrt_datas, winrt_binaries, winrt_hiddenimports = collect_all(
    "winrt", include_py_files=False
)

datas = [
    (str(source / "bridges" / "t1" / "config.json"), "bridges/t1"),
    (
        str(source / "bridges" / "hanvon" / "voice_typing_hid_config.json"),
        "bridges/hanvon",
    ),
    *winrt_datas,
]

a = Analysis(
    [str(source / "remote_bridge_hub.py")],
    pathex=[str(source)],
    binaries=winrt_binaries,
    datas=datas,
    hiddenimports=[
        "pystray._win32",
        "PIL._tkinter_finder",
        "psutil._pswindows",
        "psutil._psutil_windows",
        *winrt_hiddenimports,
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="RemoteBridgeHub",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="RemoteBridgeHub",
)
