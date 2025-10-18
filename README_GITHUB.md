# SharePoint Video Downloader

A comprehensive tool to download videos from SharePoint that are typically undownloadable through normal means.

![SharePoint Video Downloader](https://img.shields.io/badge/SharePoint-Video%20Downloader-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ðŸŽ¯ Features

- **Multiple Extraction Methods**: Uses various techniques to find video URLs including DOM inspection, network monitoring, and page source analysis
- **Authentication Support**: Handles SharePoint authentication with username/password
- **Progress Tracking**: Shows download progress with file size information
- **GUI Interface**: User-friendly graphical interface for easy operation
- **Command Line Support**: Can also be used from command line for automation
- **Multiple Video Formats**: Supports MP4, WebM, AVI, MOV, WMV, and streaming formats
- **Error Handling**: Robust error handling and logging
- **Standalone Executable**: No Python installation required for end users

## ðŸš€ Quick Start

### GUI Mode (Recommended)
1. Download the latest release
2. Run `SharePoint_Video_Downloader.exe`
3. Enter your SharePoint video URL
4. Optionally add credentials
5. Click "Start Download"

### Command Line Mode
```bash
python sharepoint_video_downloader.py <sharepoint_url> [username] [password]
```

Example:
```bash
python sharepoint_video_downloader.py https://company.sharepoint.com/sites/videos user@company.com password123
```

## ðŸ“¦ Installation

### For End Users
1. Download the latest release from the [Releases](https://github.com/YOUR_USERNAME/sharepoint-video-downloader/releases) page
2. Run the installer or use the portable version

### For Developers
1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/sharepoint-video-downloader.git
   cd sharepoint-video-downloader
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python sharepoint_gui.py
   ```

## ðŸ› ï¸ Building from Source

### Create Standalone Executable
```bash
python create_exe.py
```

### Create Installer
```bash
# For NSIS installer
makensis installer.nsi

# For Inno Setup installer
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
```

## ðŸ“– How It Works

The tool uses several methods to extract video URLs from SharePoint:

1. **DOM Inspection**: Looks for `<video>` elements and iframe embeds
2. **Data Attributes**: Extracts URLs from data attributes in video players
3. **Page Source Analysis**: Uses regex patterns to find video URLs in page source
4. **Network Monitoring**: Captures network requests to find video streams
5. **SharePoint-specific Elements**: Targets SharePoint video player components

## ðŸ” Authentication

The tool supports various SharePoint authentication methods:
- Office 365 authentication
- Active Directory authentication
- Custom login forms
- Already authenticated sessions

## ðŸ“ Supported Video Formats

- MP4
- WebM
- AVI
- MOV
- WMV
- HLS streams (M3U8)
- Other streaming formats

## ðŸ› Troubleshooting

### Chrome Driver Issues
If you encounter Chrome driver issues:
1. Make sure Chrome browser is installed
2. Update Chrome to the latest version
3. Selenium 4.x should automatically manage ChromeDriver

### Authentication Issues
If authentication fails:
1. Check your credentials
2. Try manual authentication in the browser first
3. Some SharePoint instances may require additional security measures

### No Videos Found
If no videos are detected:
1. Make sure the URL is accessible
2. Check if you have proper permissions
3. Try different extraction methods by modifying the code

## ðŸ“‹ Requirements

- Python 3.7 or higher (for development)
- Chrome browser (required for Selenium)
- Windows 10/11 (for the executable version)

## ðŸ¤ Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## ðŸ“„ License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## âš ï¸ Legal Notice

This tool is for educational and personal use only. Please ensure you have proper permissions to download videos from SharePoint sites. Respect copyright laws and organizational policies.

## ðŸ“ž Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/YOUR_USERNAME/sharepoint-video-downloader/issues) page
2. Create a new issue with detailed information
3. Include error logs and steps to reproduce

## ðŸŽ‰ Acknowledgments

- [Selenium](https://selenium.dev/) for browser automation
- [PyInstaller](https://pyinstaller.org/) for creating standalone executables
- [NSIS](https://nsis.sourceforge.io/) for installer creation

---

**Made with â¤ï¸ for the SharePoint community**
