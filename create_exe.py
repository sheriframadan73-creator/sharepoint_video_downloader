# SharePoint Video Downloader - Setup Script for PyInstaller
# This script creates a standalone executable

import PyInstaller.__main__
import os
import sys

def create_executable():
    """Create standalone executable using PyInstaller"""
    
    # Define the GUI script
    gui_script = 'sharepoint_gui.py'
    
    # PyInstaller arguments
    args = [
        gui_script,
        '--onefile',  # Create a single executable file
        '--windowed',  # Hide console window for GUI
        '--name=SharePoint_Video_Downloader',  # Name of the executable
        '--icon=icon.ico',  # Icon file (if available)
        '--add-data=config.json;.',  # Include config file
        '--add-data=README.md;.',  # Include documentation
        '--add-data=QUICK_START.md;.',  # Include quick start guide
        '--hidden-import=selenium',
        '--hidden-import=tkinter',
        '--hidden-import=requests',
        '--hidden-import=urllib3',
        '--collect-all=selenium',
        '--collect-all=tkinter',
        '--distpath=dist',
        '--workpath=build',
        '--clean'
    ]
    
    # Remove icon argument if icon file doesn't exist
    if not os.path.exists('icon.ico'):
        args = [arg for arg in args if not arg.startswith('--icon')]
    
    # Run PyInstaller
    PyInstaller.__main__.run(args)

if __name__ == '__main__':
    create_executable()
