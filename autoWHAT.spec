
# -*- mode: python ; coding: utf-8 -*-

import os
from pathlib import Path
from PyInstaller.utils.hooks import collect_all

# Collect Playwright's Python files, binaries and hidden imports.
playwright_datas, playwright_binaries, playwright_hiddenimports = (
    collect_all("playwright")
)

# Locate the Chromium browser installed by Playwright.
local_app_data = Path(os.environ["LOCALAPPDATA"])
browser_dir = local_app_data / "ms-playwright"

if not browser_dir.exists():
    raise FileNotFoundError(
        "Playwright Chromium was not found. Run: uv run playwright install chromium"
    )

# Include Chromium in the distribution.
playwright_datas.append((str(browser_dir), "playwright-browsers"))

a = Analysis(
    ["autowhat.py"],
    pathex=[],
    binaries=playwright_binaries,
    datas=playwright_datas + [("autowhat.ico", ".")],
    hiddenimports=playwright_hiddenimports,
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
    name="autoWHAT",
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
    icon=["autowhat.ico"],
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="autoWHAT",
)
