@echo off
chcp 65001 >nul
echo ================================================
echo  Kompilasi Sistem Data Mahasiswa
echo ================================================

gcc main.c linked_list.c -o program.exe -Wall

if %ERRORLEVEL% == 0 (
    echo.
    echo [OK] Kompilasi BERHASIL!
    echo Menjalankan program...
    echo.
    program.exe
) else (
    echo.
    echo [ERROR] Kompilasi GAGAL!
    echo Pastikan MinGW/GCC sudah terinstall dan ada di PATH.
    echo Download: https://www.mingw-w64.org/
    pause
)
