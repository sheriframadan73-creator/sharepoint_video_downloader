#!/usr/bin/env python3
"""
SharePoint Video Downloader GUI
A user-friendly GUI interface for downloading SharePoint videos.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import os
from sharepoint_video_downloader import SharePointVideoDownloader

class SharePointDownloaderGUI:
    def __init__(self):
        self.downloader = SharePointVideoDownloader()
        self.setup_gui()
        
    def setup_gui(self):
        """Setup the GUI interface"""
        self.root = tk.Tk()
        self.root.title("SharePoint Video Downloader")
        self.root.geometry("800x600")
        
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # URL input
        ttk.Label(main_frame, text="SharePoint Video URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_var = tk.StringVar()
        url_entry = ttk.Entry(main_frame, textvariable=self.url_var, width=70)
        url_entry.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Authentication section
        auth_frame = ttk.LabelFrame(main_frame, text="Authentication (Optional)", padding="5")
        auth_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(auth_frame, text="Username:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.username_var = tk.StringVar()
        ttk.Entry(auth_frame, textvariable=self.username_var, width=30).grid(row=0, column=1, sticky=tk.W, pady=2)
        
        ttk.Label(auth_frame, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.password_var = tk.StringVar()
        ttk.Entry(auth_frame, textvariable=self.password_var, show="*", width=30).grid(row=1, column=1, sticky=tk.W, pady=2)
        
        # Output directory
        ttk.Label(main_frame, text="Output Directory:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.output_var = tk.StringVar(value=os.getcwd())
        output_frame = ttk.Frame(main_frame)
        output_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Entry(output_frame, textvariable=self.output_var, width=60).grid(row=0, column=0, sticky=(tk.W, tk.E))
        ttk.Button(output_frame, text="Browse", command=self.browse_output_dir).grid(row=0, column=1, padx=(5, 0))
        
        # Progress section
        progress_frame = ttk.LabelFrame(main_frame, text="Download Progress", padding="5")
        progress_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)
        
        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(progress_frame, textvariable=self.status_var).grid(row=1, column=0, sticky=tk.W, pady=2)
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=10)
        
        self.download_button = ttk.Button(button_frame, text="Start Download", command=self.start_download)
        self.download_button.grid(row=0, column=0, padx=5)
        
        ttk.Button(button_frame, text="Clear", command=self.clear_fields).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.root.quit).grid(row=0, column=2, padx=5)
        
        # Log display
        log_frame = ttk.LabelFrame(main_frame, text="Log", padding="5")
        log_frame.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        self.log_text = tk.Text(log_frame, height=10, width=80)
        log_scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(7, weight=1)
        output_frame.columnconfigure(0, weight=1)
        progress_frame.columnconfigure(0, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
    def browse_output_dir(self):
        """Browse for output directory"""
        directory = filedialog.askdirectory(initialdir=self.output_var.get())
        if directory:
            self.output_var.set(directory)
    
    def clear_fields(self):
        """Clear all input fields"""
        self.url_var.set("")
        self.username_var.set("")
        self.password_var.set("")
        self.progress_var.set(0)
        self.status_var.set("Ready")
        self.log_text.delete(1.0, tk.END)
    
    def log_message(self, message):
        """Add message to log display"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def progress_callback(self, progress, downloaded, total):
        """Update progress bar"""
        self.progress_var.set(progress)
        if total > 0:
            self.status_var.set(f"Downloaded: {downloaded // 1024 // 1024} MB / {total // 1024 // 1024} MB ({progress:.1f}%)")
        else:
            self.status_var.set(f"Downloaded: {downloaded // 1024 // 1024} MB ({progress:.1f}%)")
        self.root.update()
    
    def start_download(self):
        """Start the download process"""
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a SharePoint video URL")
            return
        
        # Start download in separate thread
        self.download_button.config(state="disabled")
        self.status_var.set("Starting download...")
        
        thread = threading.Thread(target=self.download_worker, args=(url,))
        thread.daemon = True
        thread.start()
    
    def download_worker(self, url):
        """Worker thread for download process"""
        try:
            self.log_message("Setting up browser...")
            if not self.downloader.setup_driver(headless=False):
                self.log_message("ERROR: Failed to setup browser driver")
                return
            
            # Authenticate if credentials provided
            username = self.username_var.get().strip()
            password = self.password_var.get().strip()
            
            if username and password:
                self.log_message("Authenticating with SharePoint...")
                if not self.downloader.authenticate_sharepoint(url, username, password):
                    self.log_message("ERROR: Authentication failed")
                    return
            
            # Extract video URLs
            self.log_message("Extracting video URLs...")
            video_urls = self.downloader.extract_video_urls(url)
            
            if not video_urls:
                self.log_message("ERROR: No video URLs found")
                return
            
            self.log_message(f"Found {len(video_urls)} video(s)")
            
            # Download videos
            output_dir = self.output_var.get()
            os.makedirs(output_dir, exist_ok=True)
            
            for i, video_url in enumerate(video_urls):
                self.log_message(f"Downloading video {i+1}/{len(video_urls)}: {video_url}")
                filename = self.downloader.get_video_filename(video_url, i)
                output_path = os.path.join(output_dir, filename)
                
                if self.downloader.download_video(video_url, output_path, self.progress_callback):
                    self.log_message(f"Successfully downloaded: {filename}")
                else:
                    self.log_message(f"Failed to download: {filename}")
            
            self.log_message("Download process completed!")
            
        except Exception as e:
            self.log_message(f"ERROR: {e}")
        finally:
            self.downloader.close_driver()
            self.download_button.config(state="normal")
            self.status_var.set("Ready")
    
    def run(self):
        """Run the GUI application"""
        self.root.mainloop()

def main():
    """Main function"""
    app = SharePointDownloaderGUI()
    app.run()

if __name__ == "__main__":
    main()
