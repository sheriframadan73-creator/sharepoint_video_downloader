# SharePoint Video Downloader

A comprehensive tool to download videos from SharePoint that are typically undownloadable through normal means.

## Features

- **Multiple Extraction Methods**: Uses various techniques to find video URLs including DOM inspection, network monitoring, and page source analysis
- **Authentication Support**: Handles SharePoint authentication with username/password
- **Progress Tracking**: Shows download progress with file size information
- **GUI Interface**: User-friendly graphical interface for easy operation
- **Command Line Support**: Can also be used from command line for automation
- **Multiple Video Formats**: Supports MP4, WebM, AVI, MOV, WMV, and streaming formats
- **Error Handling**: Robust error handling and logging

## Installation

1. Install Python 3.7 or higher
2. Install Chrome browser (required for Selenium)
3. Install ChromeDriver (will be handled automatically by Selenium 4.x)
4. Install required packages:

```bash
pip install -r requirements.txt
```

## Usage

### GUI Mode (Recommended)

Run the graphical interface:

```bash
python sharepoint_gui.py
```

1. Enter the SharePoint video URL
2. Optionally enter username and password for authentication
3. Choose output directory
4. Click "Start Download"

### Command Line Mode

```bash
python sharepoint_video_downloader.py <sharepoint_url> [username] [password]
```

Example:
```bash
python sharepoint_video_downloader.py https://company.sharepoint.com/sites/videos user@company.com password123
```

## How It Works

The tool uses several methods to extract video URLs from SharePoint:

1. **DOM Inspection**: Looks for `<video>` elements and iframe embeds
2. **Data Attributes**: Extracts URLs from data attributes in video players
3. **Page Source Analysis**: Uses regex patterns to find video URLs in page source
4. **Network Monitoring**: Captures network requests to find video streams
5. **SharePoint-specific Elements**: Targets SharePoint video player components

## Authentication

The tool supports various SharePoint authentication methods:
- Office 365 authentication
- Active Directory authentication
- Custom login forms
- Already authenticated sessions

## Supported Video Formats

- MP4
- WebM
- AVI
- MOV
- WMV
- HLS streams (M3U8)
- Other streaming formats

## Troubleshooting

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

## Legal Notice

This tool is for educational and personal use only. Please ensure you have proper permissions to download videos from SharePoint sites. Respect copyright laws and organizational policies.

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is provided as-is for educational purposes.
