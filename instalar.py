import os
import sys
import time
import subprocess
from pathlib import Path

PASTA = Path(__file__).resolve().parent
APP_PY = PASTA / "ssd_optimizer_pro.py"

if not APP_PY.exists():
    print("ERRO: Crie primeiro o arquivo ssd_optimizer_pro.py nesta pasta!")
    sys.exit(1)

# Fecha o executavel caso ainda esteja aberto para evitar WinError 5
subprocess.run(
    ["taskkill", "/F", "/IM", "SSD_Optimizer_Pro.exe"],
    capture_output=True,
    creationflags=0x08000000,
)
time.sleep(0.5)

(PASTA / ".gitignore").write_text("config.json\n.env\n__pycache__/\nbuild/\ndist/\n*.spec\n", encoding="utf-8")

pythonw = Path(sys.executable).with_name("pythonw.exe")
exec_py = f'"{pythonw}"' if pythonw.exists() else f'"{sys.executable}"'
(PASTA / "Abrir_SSD_Optimizer.bat").write_text(
    f'@echo off\ncd /d "%~dp0"\nstart "" {exec_py} "%~dp0ssd_optimizer_pro.py"\n',
    encoding="utf-8",
)

(PASTA / "Abrir_no_VSCode.bat").write_text(
    '@echo off\ncd /d "%~dp0"\ncode .\n',
    encoding="utf-8",
)

print("1/2 Instalando dependencias...")
subprocess.run(
    [sys.executable, "-m", "pip", "install", "customtkinter", "send2trash", "google-genai", "pyinstaller"],
    check=False,
)

print("2/2 Gerando SSD_Optimizer_Pro.exe...")
subprocess.run(
    [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm", "--onefile", "--windowed",
        "--name", "SSD_Optimizer_Pro",
        "--collect-all", "customtkinter",
        str(APP_PY),
    ],
    cwd=str(PASTA),
    check=False,
)

exe_dist = PASTA / "dist" / "SSD_Optimizer_Pro.exe"
exe_final = PASTA / "SSD_Optimizer_Pro.exe"
if exe_dist.exists():
    if exe_final.exists():
        os.unlink(exe_final)
    exe_dist.replace(exe_final)
    print(f"\nPRONTO! Executavel atualizado em: {exe_final}")