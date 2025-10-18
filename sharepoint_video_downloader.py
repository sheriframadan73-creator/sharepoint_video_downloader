#!/usr/bin/env python3
"""
SharePoint Video Downloader Tool
A comprehensive tool to download videos from SharePoint that are typically undownloadable.
"""

import os
import sys
import json
import time
import requests
import threading
from urllib.parse import urlparse, parse_qs
from pathlib import Path
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import queue
import logging

class SharePointVideoDownloader:
    def __init__(self):
        self.session = requests.Session()
        self.driver = None
        self.download_queue = queue.Queue()
        self.setup_logging()
        
    def setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('sharepoint_downloader.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def setup_driver(self, headless=False):
        """Setup Chrome WebDriver with necessary options"""
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Add user agent to avoid detection
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            return True
        except Exception as e:
            self.logger.error(f"Failed to setup Chrome driver: {e}")
            return False
    def authenticate_sharepoint(self, url, username=None, password=None):
        """Authenticate with SharePoint"""
        try:
            self.logger.info(f"Navigating to SharePoint URL: {url}")
            self.driver.get(url)
            
            # Wait for page to load
            time.sleep(3)
            
            # Check if we're already authenticated
            if "login" not in self.driver.current_url.lower():
                self.logger.info("Already authenticated or no login required")
                return True
            
            # Handle different authentication methods
            if username and password:
                # Try to find login form
                try:
                    username_field = WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.ID, "i0116"))
                    )
                    username_field.send_keys(username)
                    
                    next_button = self.driver.find_element(By.ID, "idSIButton9")
                    next_button.click()
                    
                    time.sleep(2)
                    
                    password_field = WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.ID, "i0118"))
                    )
                    password_field.send_keys(password)
                    
                    signin_button = self.driver.find_element(By.ID, "idSIButton9")
                    signin_button.click()
                    
                    time.sleep(5)
                    
                except TimeoutException:
                    self.logger.warning("Could not find standard login form, trying alternative methods")
                    # Try alternative login selectors
                    alternative_selectors = [
                        ("input[type='email']", "input[type='password']"),
                        ("input[name='username']", "input[name='password']"),
                        ("#username", "#password"),
                        (".username", ".password")
                    ]
                    
                    for user_sel, pass_sel in alternative_selectors:
                        try:
                            user_field = self.driver.find_element(By.CSS_SELECTOR, user_sel)
                            pass_field = self.driver.find_element(By.CSS_SELECTOR, pass_sel)
                            
                            user_field.send_keys(username)
                            pass_field.send_keys(password)
                            
                            # Find and click submit button
                            submit_buttons = self.driver.find_elements(By.CSS_SELECTOR, 
                                "input[type='submit'], button[type='submit'], .submit, #submit")
                            if submit_buttons:
                                submit_buttons[0].click()
                                break
                        except NoSuchElementException:
                            continue
            
            # Wait for authentication to complete
            time.sleep(5)
            
            # Check if authentication was successful
            if "login" not in self.driver.current_url.lower():
                self.logger.info("Authentication successful")
                return True
            else:
                self.logger.error("Authentication failed")
                return False
                
        except Exception as e:
            self.logger.error(f"Authentication error: {e}")
            return False
    def extract_video_urls(self, page_url):
        """Extract video URLs from SharePoint page"""
        video_urls = []
        
        try:
            self.logger.info(f"Extracting video URLs from: {page_url}")
            self.driver.get(page_url)
            time.sleep(5)
            
            # Method 1: Look for video elements
            video_elements = self.driver.find_elements(By.TAG_NAME, "video")
            for video in video_elements:
                src = video.get_attribute("src")
                if src:
                    video_urls.append(src)
                    self.logger.info(f"Found video URL: {src}")
            
            # Method 2: Look for iframe embeds
            iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
            for iframe in iframes:
                src = iframe.get_attribute("src")
                if src and ("video" in src.lower() or "stream" in src.lower()):
                    video_urls.append(src)
                    self.logger.info(f"Found iframe video: {src}")
            
            # Method 3: Look for SharePoint video player elements
            video_players = self.driver.find_elements(By.CSS_SELECTOR, 
                ".video-player, .sp-video, .ms-video, [data-video], [class*='video']")
            for player in video_players:
                # Try to extract video URL from data attributes
                for attr in ['data-src', 'data-video-url', 'data-stream-url']:
                    url = player.get_attribute(attr)
                    if url:
                        video_urls.append(url)
                        self.logger.info(f"Found video URL in {attr}: {url}")
            
            # Method 4: Look for direct video links in page source
            page_source = self.driver.page_source
            video_patterns = [
                r'https?://[^"\s]+\.mp4[^"\s]*',
                r'https?://[^"\s]+\.webm[^"\s]*',
                r'https?://[^"\s]+\.avi[^"\s]*',
                r'https?://[^"\s]+\.mov[^"\s]*',
                r'https?://[^"\s]+\.wmv[^"\s]*',
                r'https?://[^"\s]*stream[^"\s]*\.m3u8[^"\s]*',
                r'https?://[^"\s]*video[^"\s]*\.mp4[^"\s]*'
            ]
            
            for pattern in video_patterns:
                matches = re.findall(pattern, page_source)
                for match in matches:
                    if match not in video_urls:
                        video_urls.append(match)
                        self.logger.info(f"Found video URL in page source: {match}")
            
            return list(set(video_urls))  # Remove duplicates
            
        except Exception as e:
            self.logger.error(f"Error extracting video URLs: {e}")
            return video_urls
    def download_video(self, url, output_path, progress_callback=None):
        """Download video from URL with progress tracking"""
        try:
            self.logger.info(f"Starting download: {url}")
            
            # Get file size
            response = self.session.head(url, stream=True)
            total_size = int(response.headers.get('content-length', 0))
            
            if total_size == 0:
                self.logger.warning("Could not determine file size")
            
            # Download with progress
            response = self.session.get(url, stream=True)
            response.raise_for_status()
            
            downloaded = 0
            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        
                        if progress_callback and total_size > 0:
                            progress = (downloaded / total_size) * 100
                            progress_callback(progress, downloaded, total_size)
            
            self.logger.info(f"Download completed: {output_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Download failed: {e}")
            return False
    
    def get_video_filename(self, url, index=0):
        """Generate filename for video download"""
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename or '.' not in filename:
            # Try to extract from query parameters
            query_params = parse_qs(parsed_url.query)
            if 'filename' in query_params:
                filename = query_params['filename'][0]
            else:
                filename = f"sharepoint_video_{index + 1}.mp4"
        
        # Clean filename
        filename = re.sub(r'[^\w\-_\.]', '_', filename)
        return filename
    
    def close_driver(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            self.driver = None
def main():
    """Main function for command line usage"""
    print("SharePoint Video Downloader")
    print("=" * 30)
    
    if len(sys.argv) < 2:
        print("Usage: python sharepoint_video_downloader.py <sharepoint_url> [username] [password]")
        print("Example: python sharepoint_video_downloader.py https://company.sharepoint.com/sites/videos")
        return
    
    url = sys.argv[1]
    username = sys.argv[2] if len(sys.argv) > 2 else None
    password = sys.argv[3] if len(sys.argv) > 3 else None
    
    downloader = SharePointVideoDownloader()
    
    try:
        print("Setting up browser...")
        if not downloader.setup_driver(headless=False):
            print("ERROR: Failed to setup browser driver. Make sure Chrome and ChromeDriver are installed.")
            return
        
        # Authenticate if credentials provided
        if username and password:
            print("Authenticating with SharePoint...")
            if not downloader.authenticate_sharepoint(url, username, password):
                print("ERROR: Authentication failed")
                return
        
        # Extract video URLs
        print("Extracting video URLs...")
        video_urls = downloader.extract_video_urls(url)
        
        if not video_urls:
            print("ERROR: No video URLs found")
            return
        
        print(f"Found {len(video_urls)} video(s)")
        
        # Download videos
        output_dir = "downloads"
        os.makedirs(output_dir, exist_ok=True)
        
        for i, video_url in enumerate(video_urls):
            print(f"\nDownloading video {i+1}/{len(video_urls)}: {video_url}")
            filename = downloader.get_video_filename(video_url, i)
            output_path = os.path.join(output_dir, filename)
            
            if downloader.download_video(video_url, output_path):
                print(f"Successfully downloaded: {filename}")
            else:
                print(f"Failed to download: {filename}")
        
        print("\nDownload process completed!")
        
    except Exception as e:
        print(f"ERROR: {e}")
    finally:
        downloader.close_driver()

if __name__ == "__main__":
    main()
