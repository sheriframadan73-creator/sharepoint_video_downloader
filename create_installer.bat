@echo off
title SharePoint Video Downloader - Complete Setup Creator
echo.
echo ===============================================
echo  SharePoint Video Downloader - Setup Creator
echo ===============================================
echo.

echo This script will create a complete installer for SharePoint Video Downloader
echo.

echo [STEP 1] Installing PyInstaller and dependencies...
echo ------------------------------------------------
pip install pyinstaller
pip install -r requirements.txt

echo.
echo [STEP 2] Creating standalone executable...
echo ----------------------------------------
python create_exe.py

echo.
echo [STEP 3] Preparing installer files...
echo -----------------------------------
if not exist "installer" mkdir installer
copy "dist\SharePoint_Video_Downloader.exe" "installer\" >nul 2>&1
copy "config.json" "installer\" >nul 2>&1
copy "README.md" "installer\" >nul 2>&1
copy "QUICK_START.md" "installer\" >nul 2>&1
copy "requirements.txt" "installer\" >nul 2>&1

echo.
echo [STEP 4] Creating installer options...
echo ------------------------------------
echo.
echo Choose your installer method:
echo.
echo [1] NSIS Installer (Recommended - Free, Easy)
echo [2] Inno Setup Installer (Professional)
echo [3] Simple ZIP Package
echo [4] All of the above
echo.
set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" goto nsis
if "%choice%"=="2" goto inno
if "%choice%"=="3" goto zip
if "%choice%"=="4" goto all
goto invalid

:nsis
echo.
echo Creating NSIS installer...
echo Download NSIS from https://nsis.sourceforge.io/Download
echo Then run: makensis installer.nsi
echo The setup.exe will be created in the current directory.
goto end

:inno
echo.
echo Creating Inno Setup installer...
echo Download Inno Setup from https://jrsoftware.org/isinfo.php
echo Then run: "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
echo The setup.exe will be created in the installer folder.
goto end

:zip
echo.
echo Creating ZIP package...
powershell -command "Compress-Archive -Path 'installer\*' -DestinationPath 'SharePointVideoDownloader.zip' -Force"
echo ZIP package created: SharePointVideoDownloader.zip
goto end

:all
echo.
echo Creating all installer types...
powershell -command "Compress-Archive -Path 'installer\*' -DestinationPath 'SharePointVideoDownloader.zip' -Force"
echo ZIP package created: SharePointVideoDownloader.zip
echo.
echo For NSIS: Download NSIS and run: makensis installer.nsi
echo For Inno Setup: Download Inno Setup and run: "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
goto end

:invalid
echo Invalid choice. Please run the script again.
goto end

:end
echo.
echo ===============================================
echo Setup creation completed!
echo ===============================================
echo.
echo Files created:
echo - SharePoint_Video_Downloader.exe (in installer folder)
echo - Configuration and documentation files
echo - Installer scripts for NSIS and Inno Setup
echo - ZIP package (if selected)
echo.
echo Next steps:
echo 1. Install the required installer tool (NSIS or Inno Setup)
echo 2. Run the installer script to create setup.exe
echo 3. Distribute the setup.exe to users
echo.
pause
