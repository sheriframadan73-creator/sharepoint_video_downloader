@echo off
title SharePoint Video Downloader - Setup Creator
echo.
echo SharePoint Video Downloader - Setup Creator
echo ==========================================
echo.

echo [1/5] Installing PyInstaller...
pip install pyinstaller

echo.
echo [2/5] Installing additional dependencies...
pip install -r requirements.txt

echo.
echo [3/5] Creating standalone executable...
python create_exe.py

echo.
echo [4/5] Creating installer directory...
if not exist "installer" mkdir installer

echo.
echo [5/5] Creating setup files...
copy "dist\SharePoint_Video_Downloader.exe" "installer\" >nul 2>&1
copy "config.json" "installer\" >nul 2>&1
copy "README.md" "installer\" >nul 2>&1
copy "QUICK_START.md" "installer\" >nul 2>&1

echo.
echo Setup files created successfully!
echo.
echo To create the installer:
echo 1. Install Inno Setup from https://jrsoftware.org/isinfo.php
echo 2. Right-click on installer.iss and select "Compile"
echo 3. The setup.exe will be created in the installer folder
echo.
echo Or run: "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
echo.
pause
