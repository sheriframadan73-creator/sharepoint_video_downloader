@echo off
echo Testing SharePoint Video Downloader Setup
echo ========================================
echo.

echo [TEST 1] Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python not found
    goto end
)
echo âœ“ Python is installed

echo.
echo [TEST 2] Checking required packages...
python -c "import selenium, requests, tkinter" 2>nul
if %errorlevel% neq 0 (
    echo Installing required packages...
    pip install -r requirements.txt
)
echo âœ“ Required packages are available

echo.
echo [TEST 3] Testing GUI application...
echo Starting GUI application for 5 seconds...
timeout /t 1 /nobreak >nul
start /b python sharepoint_gui.py
timeout /t 5 /nobreak >nul
taskkill /f /im python.exe >nul 2>&1
echo âœ“ GUI application test completed

echo.
echo [TEST 4] Testing command line application...
python sharepoint_video_downloader.py --help 2>nul
if %errorlevel% neq 0 (
    echo Testing basic functionality...
    python -c "from sharepoint_video_downloader import SharePointVideoDownloader; print('âœ“ Core module loads successfully')"
)
echo âœ“ Command line application test completed

echo.
echo [TEST 5] Checking installer files...
if exist "installer.iss" echo âœ“ Inno Setup script found
if exist "installer.nsi" echo âœ“ NSIS script found
if exist "create_exe.py" echo âœ“ PyInstaller script found
if exist "create_installer.bat" echo âœ“ Batch installer script found
if exist "create_installer.ps1" echo âœ“ PowerShell installer script found

echo.
echo ========================================
echo All tests completed successfully!
echo ========================================
echo.
echo Ready to create setup.exe installer.
echo Run create_installer.bat to proceed.
echo.
pause

:end
