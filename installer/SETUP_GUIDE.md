# SharePoint Video Downloader - Complete Setup Guide

## ðŸš€ Creating setup.exe Installer

### Quick Start (Easiest Method):

1. **Run the automated setup:**
   ```
   create_installer.bat
   ```
   OR
   ```
   .\create_installer.ps1
   ```

2. **Choose your installer type:**
   - NSIS (Recommended - Free)
   - Inno Setup (Professional)
   - Simple ZIP package
   - All of the above

### Manual Method:

#### Step 1: Install Dependencies
```bash
pip install pyinstaller
pip install -r requirements.txt
```

#### Step 2: Create Executable
```bash
python create_exe.py
```

#### Step 3: Create Installer

**Option A: NSIS Installer (Recommended)**
1. Download NSIS from: https://nsis.sourceforge.io/Download
2. Install NSIS
3. Run: `makensis installer.nsi`
4. Your setup.exe will be created!

**Option B: Inno Setup Installer**
1. Download Inno Setup from: https://jrsoftware.org/isinfo.php
2. Install Inno Setup
3. Run: `"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss`
4. Your setup.exe will be created in the installer folder!

### What the Installer Includes:

âœ… **Standalone Executable** - No Python installation required
âœ… **Desktop Shortcut** - Easy access from desktop
âœ… **Start Menu Entry** - Professional installation
âœ… **Uninstaller** - Clean removal
âœ… **Configuration Files** - All settings included
âœ… **Documentation** - README and Quick Start guide
âœ… **Auto-detection** - Checks for Chrome browser
âœ… **Registry Integration** - Proper Windows integration

### Testing Your Installer:

1. Run `test_setup.bat` to verify everything works
2. Test the created executable
3. Test the installer on a clean system

### Distribution:

- **setup.exe** - Professional Windows installer
- **SharePointVideoDownloader.zip** - Portable version
- **SharePoint_Video_Downloader.exe** - Standalone executable

### Features of the Installer:

ðŸ”§ **Professional Installation Process**
ðŸ”§ **Automatic Chrome Detection**
ðŸ”§ **Desktop and Start Menu Shortcuts**
ðŸ”§ **Proper Uninstall Support**
ðŸ”§ **Registry Integration**
ðŸ”§ **Error Handling**
ðŸ”§ **Progress Indicators**

### Troubleshooting:

- **Python not found**: Install Python 3.7+ from python.org
- **Chrome not found**: Install Google Chrome browser
- **Permission errors**: Run as administrator
- **Import errors**: Run `pip install -r requirements.txt`

### File Structure After Setup:

```
sharepoint_video_downloader/
â”œâ”€â”€ SharePoint_Video_Downloader.exe    # Main executable
â”œâ”€â”€ config.json                        # Configuration
â”œâ”€â”€ README.md                          # Documentation
â”œâ”€â”€ QUICK_START.md                     # Quick guide
â”œâ”€â”€ installer.nsi                      # NSIS installer script
â”œâ”€â”€ installer.iss                      # Inno Setup script
â”œâ”€â”€ create_exe.py                      # PyInstaller script
â”œâ”€â”€ create_installer.bat               # Batch setup script
â”œâ”€â”€ create_installer.ps1               # PowerShell setup script
â”œâ”€â”€ test_setup.bat                     # Test script
â””â”€â”€ installer/                         # Installer files folder
    â”œâ”€â”€ SharePoint_Video_Downloader.exe
    â”œâ”€â”€ config.json
    â”œâ”€â”€ README.md
    â””â”€â”€ QUICK_START.md
```

## ðŸŽ¯ Ready to Create setup.exe!

Run any of these commands to start:
- `create_installer.bat` (Windows Batch)
- `.\create_installer.ps1` (PowerShell)
- `python create_exe.py` (Direct method)

Your professional SharePoint Video Downloader installer will be ready in minutes!
