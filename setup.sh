#!/bin/bash
echo "SharePoint Video Downloader Setup"
echo "================================"

echo "Installing required packages..."
pip install -r requirements.txt

echo ""
echo "Setup complete!"
echo ""
echo "To run the GUI version:"
echo "python sharepoint_gui.py"
echo ""
echo "To run the command line version:"
echo "python sharepoint_video_downloader.py <sharepoint_url> [username] [password]"
