# SharePoint Video Downloader - Quick Start Guide

## Files Overview:
- `sharepoint_video_downloader.py` - Main command-line tool
- `sharepoint_gui.py` - Graphical user interface
- `advanced_sharepoint_downloader.py` - Enhanced version with advanced features
- `requirements.txt` - Python dependencies
- `config.json` - Configuration settings
- `setup.bat` / `setup.sh` - Installation scripts
- `run_gui.bat` - Quick GUI launcher
- `README.md` - Detailed documentation

## Quick Start:

### Method 1: GUI (Easiest)
1. Double-click `run_gui.bat` to start the graphical interface
2. Enter your SharePoint video URL
3. Optionally add username/password for authentication
4. Click "Start Download"

### Method 2: Command Line
1. Open command prompt/terminal
2. Navigate to the folder
3. Run: `python sharepoint_video_downloader.py <sharepoint_url> [username] [password]`

### Method 3: Setup First
1. Run `setup.bat` (Windows) or `setup.sh` (Linux/Mac) to install dependencies
2. Then use either GUI or command line method

## Example Usage:
```
python sharepoint_video_downloader.py https://company.sharepoint.com/sites/videos user@company.com mypassword
```

## Troubleshooting:
- Make sure Chrome browser is installed
- Check that you have internet connection
- Verify SharePoint URL is accessible
- Check the log files for detailed error messages

## Features:
âœ… Multiple video extraction methods
âœ… Authentication support
âœ… Progress tracking
âœ… GUI and command-line interfaces
âœ… Support for various video formats
âœ… Error handling and logging
âœ… Configurable settings

## Legal Notice:
Use responsibly and ensure you have permission to download videos from SharePoint sites.
