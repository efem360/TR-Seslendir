@echo off
chcp 65001 >nul
title Turkce Sesli Okuyucu v2.2
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo [1/3] Sanal ortam olusturuluyor...
    py -3.12 -m venv .venv
    if errorlevel 1 (
        echo Python 3.12 bulunamadi. Python 3.12 64-bit kurulu olmali.
        pause
        exit /b 1
    )
)

echo [2/3] Temel paketler kontrol ediliyor...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo Paket kurulumu basarisiz.
    pause
    exit /b 1
)

echo [3/3] Uygulama baslatiliyor...
".venv\Scripts\python.exe" main.py
pause
