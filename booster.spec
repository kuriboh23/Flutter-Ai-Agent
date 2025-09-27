# booster.spec

block_cipher = None

a = Analysis(
    ['main.py'],                 # ✅ Entry point
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    runtime_hooks=[],
    excludes=[]
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='flutter_agent',                      # 🔁 This becomes flutter_agent.exe
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True                         # ✅ Shows logs in terminal
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    name='booster'
)