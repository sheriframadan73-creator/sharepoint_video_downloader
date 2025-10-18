# SharePoint Video Downloader - PowerShell Setup Script
# This script automates the entire setup process

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "  SharePoint Video Downloader - Setup Creator" -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "âœ“ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "âœ— Python not found. Please install Python 3.7+ first." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Install dependencies
Write-Host ""
Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install pyinstaller
pip install -r requirements.txt

# Create executable
Write-Host ""
Write-Host "Creating standalone executable..." -ForegroundColor Yellow
python create_exe.py

# Create installer directory
if (!(Test-Path "installer")) {
    New-Item -ItemType Directory -Name "installer"
}

# Copy files to installer directory
Write-Host ""
Write-Host "Preparing installer files..." -ForegroundColor Yellow
Copy-Item "dist\SharePoint_Video_Downloader.exe" "installer\" -ErrorAction SilentlyContinue
Copy-Item "config.json" "installer\" -ErrorAction SilentlyContinue
Copy-Item "README.md" "installer\" -ErrorAction SilentlyContinue
Copy-Item "QUICK_START.md" "installer\" -ErrorAction SilentlyContinue
Copy-Item "requirements.txt" "installer\" -ErrorAction SilentlyContinue

# Create ZIP package
Write-Host ""
Write-Host "Creating ZIP package..." -ForegroundColor Yellow
Compress-Archive -Path "installer\*" -DestinationPath "SharePointVideoDownloader.zip" -Force

Write-Host ""
Write-Host "âœ“ Setup creation completed!" -ForegroundColor Green
Write-Host ""
Write-Host "Files created:" -ForegroundColor Cyan
Write-Host "- SharePoint_Video_Downloader.exe (standalone executable)" -ForegroundColor White
Write-Host "- SharePointVideoDownloader.zip (portable package)" -ForegroundColor White
Write-Host "- installer.nsi (NSIS installer script)" -ForegroundColor White
Write-Host "- installer.iss (Inno Setup installer script)" -ForegroundColor White
Write-Host ""
Write-Host "To create setup.exe installer:" -ForegroundColor Yellow
Write-Host "1. Download NSIS from: https://nsis.sourceforge.io/Download" -ForegroundColor White
Write-Host "2. Run: makensis installer.nsi" -ForegroundColor White
Write-Host ""
Write-Host "Or download Inno Setup from: https://jrsoftware.org/isinfo.php" -ForegroundColor White
Write-Host "Then run: 'C:\Program Files (x86)\Inno Setup 6\ISCC.exe' installer.iss" -ForegroundColor White
Write-Host ""
Read-Host "Press Enter to exit"
