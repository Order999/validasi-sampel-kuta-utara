@echo off
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo [1/2] Membuat virtual environment lokal...
    python -m venv venv
    if errorlevel 1 (
        echo Gagal membuat venv. Pastikan Python 3 sudah terpasang dan ada di PATH.
        pause
        exit /b 1
    )
    echo [2/2] Memasang dependensi dari requirements.txt...
    venv\Scripts\python.exe -m pip install --upgrade pip
    venv\Scripts\pip.exe install -r requirements.txt
    if errorlevel 1 (
        echo Gagal memasang paket. Periksa koneksi internet dan ulangi.
        pause
        exit /b 1
    )
)

echo Menjalankan Aplikasi Validasi Sampel Kuta Utara...
venv\Scripts\streamlit.exe run app.py
pause
