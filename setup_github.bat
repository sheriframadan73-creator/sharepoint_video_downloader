@echo off
title SharePoint Video Downloader - GitHub Setup
echo.
echo ===============================================
echo  SharePoint Video Downloader - GitHub Setup
echo ===============================================
echo.

echo This script will help you set up Git and push to GitHub
echo.

echo [STEP 1] Checking Git installation...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Git is not installed.
    echo Please download and install Git from: https://git-scm.com/download/win
    echo.
    echo After installing Git, run this script again.
    pause
    exit /b 1
) else (
    echo Git is installed.
)

echo.
echo [STEP 2] Initializing Git repository...
git init
if %errorlevel% neq 0 (
    echo Failed to initialize Git repository.
    pause
    exit /b 1
)

echo.
echo [STEP 3] Adding files to Git...
git add .
if %errorlevel% neq 0 (
    echo Failed to add files to Git.
    pause
    exit /b 1
)

echo.
echo [STEP 4] Creating initial commit...
git commit -m "Initial commit: SharePoint Video Downloader"
if %errorlevel% neq 0 (
    echo Failed to create commit.
    pause
    exit /b 1
)

echo.
echo [STEP 5] Repository setup complete!
echo.
echo Next steps:
echo 1. Go to https://github.com
echo 2. Create a new repository named "sharepoint-video-downloader"
echo 3. Don't initialize with README (we already have files)
echo 4. Copy the repository URL
echo 5. Run the following commands:
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/sharepoint-video-downloader.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo Or use GitHub Desktop for easier setup.
echo.
pause
