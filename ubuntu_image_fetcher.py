#!/usr/bin/env python3
"""
Ubuntu-Inspired Image Fetcher
"I am because we are" - Ubuntu Philosophy

This script embodies the Ubuntu principle of community and sharing by respectfully
fetching images from the global web community and organizing them for later appreciation.

Author: Ubuntu Community Learner
"""

import os
import requests
import hashlib
from urllib.parse import urlparse, unquote
from pathlib import Path
import time

class UbuntuImageFetcher:
    """
    A class that embodies Ubuntu principles while fetching images from the web.
    
    Ubuntu Principles Implemented:
    - Community: Connects to the wider web community
    - Respect: Handles errors gracefully without crashing
    - Sharing: Organizes fetched images for later sharing
    - Practicality: Creates a tool that serves a real need
    """
    
    def __init__(self, directory_name="Fetched_Images"):
        self.directory = Path(directory_name)
        self.session = requests.Session()
        # Set a respectful User-Agent header
        self.session.headers.update({
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Educational Purpose; Respectful Bot)'
        })
        self.downloaded_hashes = set()  # For duplicate prevention
    
    def create_directory(self):
        """
        Create the images directory if it doesn't exist.
        Uses Ubuntu principle of preparation and organization.
        """
        try:
            self.directory.mkdir(exist_ok=True)
            print(f"✓ Directory '{self.directory}' is ready for our community sharing.")
        except PermissionError:
            print(f"✗ Permission denied creating directory '{self.directory}'. Ubuntu teaches us to respect boundaries.")
            return False
        except Exception as e:
            print(f"✗ Unexpected error creating directory: {e}")
            return False
        return True
    
    def extract_filename_from_url(self, url):
        """
        Extract filename from URL, implementing Ubuntu's practical wisdom.
        If no filename is found, generate one based on the URL hash.
        """
        parsed_url = urlparse(url)
        filename = unquote(os.path.basename(parsed_url.path))
        
        # If no filename or extension, generate one
        if not filename or '.' not in filename:
            # Create a hash-based filename
            url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
            filename = f"ubuntu_image_{url_hash}.jpg"  # Default to jpg
        
        # Ensure filename is safe for filesystem
        filename = "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_', '-')).strip()
        return filename
    
    def check_important_headers(self, response):
        """
        Check important HTTP headers before saving content.
        Ubuntu teaches us to be mindful and respectful.
        """
        headers_info = {
            'content_type': response.headers.get('content-type', 'unknown'),
            'content_length': response.headers.get('content-length', 'unknown'),
            'server': response.headers.get('server', 'unknown'),
            'last_modified': response.headers.get('last-modified', 'unknown')
        }
        
        print(f"📋 Server shared these details:")
        for key, value in headers_info.items():
            print(f"   {key.replace('_', ' ').title()}: {value}")
        
        # Check if it's actually an image
        content_type = headers_info['content_type'].lower()
        if not any(img_type in content_type for img_type in ['image/', 'jpeg', 'jpg', 'png', 'gif', 'webp']):
            print(f"⚠️  Warning: Content type '{content_type}' may not be an image.")
            return False
        
        return True
    
    def calculate_content_hash(self, content):
        """Calculate hash of content to prevent duplicates."""
        return hashlib.md5(content).hexdigest()
    
    def download_image(self, url):
        """
        Download an image from URL with Ubuntu principles of respect and community.
        """
        print(f"\n🌍 Connecting to the global community at: {url}")
        
        try:
            # Make request with timeout (being respectful of server resources)
            response = self.session.get(url, timeout=10, stream=True)
            
            # Check for HTTP errors (Ubuntu principle of respect)
            response.raise_for_status()
            
            print(f"✓ Successfully connected! Server responded with status {response.status_code}")
            
            # Check important headers
            if not self.check_important_headers(response):
                proceed = input("🤔 Continue anyway? (y/N): ").lower().strip()
                if proceed != 'y':
                    print("👍 Respecting your decision to skip this resource.")
                    return False
            
            # Get the content
            content = response.content
            
            # Check for duplicates (Ubuntu principle of avoiding waste)
            content_hash = self.calculate_content_hash(content)
            if content_hash in self.downloaded_hashes:
                print("🔄 This image has already been downloaded. Ubuntu teaches us not to waste resources.")
                return False
            
            # Extract filename
            filename = self.extract_filename_from_url(url)
            filepath = self.directory / filename
            
            # Handle filename conflicts
            counter = 1
            original_stem = filepath.stem
            while filepath.exists():
                filepath = self.directory / f"{original_stem}_{counter}{filepath.suffix}"
                counter += 1
            
            # Save the image (Ubuntu principle of sharing and preservation)
            with open(filepath, 'wb') as f:
                f.write(content)
            
            # Remember this hash
            self.downloaded_hashes.add(content_hash)
            
            file_size = len(content) / 1024  # Size in KB
            print(f"✓ Image saved successfully as '{filepath.name}' ({file_size:.1f} KB)")
            print(f"🤝 Thank you for sharing this resource with our Ubuntu community!")
            
            return True
            
        except requests.exceptions.Timeout:
            print("⏰ Connection timed out. The server may be busy - Ubuntu teaches us patience.")
        except requests.exceptions.ConnectionError:
            print("🌐 Could not connect to the server. Ubuntu reminds us that not all paths are always open.")
        except requests.exceptions.HTTPError as e:
            print(f"📡 Server responded with error {e.response.status_code}: {e}")
            print("🙏 Ubuntu teaches us to respect when servers say 'no'.")
        except requests.exceptions.RequestException as e:
            print(f"🔗 Network request failed: {e}")
            print("💭 Ubuntu reminds us that connection is not always possible.")
        except PermissionError:
            print(f"🔒 Permission denied saving file. Ubuntu teaches us to respect system boundaries.")
        except Exception as e:
            print(f"🤔 Unexpected error occurred: {e}")
            print("🌱 Ubuntu teaches us that from every challenge, we learn and grow.")
        
        return False
    
    def download_multiple_images(self, urls):
        """
        Download multiple images, implementing Ubuntu's community principle.
        """
        print(f"\n🌟 Beginning Ubuntu community image gathering...")
        print(f"📥 Processing {len(urls)} URLs from our global community")
        
        successful_downloads = 0
        
        for i, url in enumerate(urls, 1):
            print(f"\n--- Image {i}/{len(urls)} ---")
            if self.download_image(url.strip()):
                successful_downloads += 1
            
            # Be respectful - small delay between requests
            if i < len(urls):
                print("⏳ Pausing briefly to be respectful to servers...")
                time.sleep(1)
        
        print(f"\n🎉 Ubuntu community gathering complete!")
        print(f"✅ Successfully downloaded {successful_downloads}/{len(urls)} images")
        print(f"📁 All images are organized in the '{self.directory}' directory")
        print("🤝 'I am because we are' - Your collection represents our shared digital community!")

def get_safety_tips():
    """Provide safety tips for downloading files from unknown sources."""
    tips = """
    🛡️  UBUNTU SAFETY WISDOM - Precautions for Unknown Sources:
    
    1. 🔍 Always verify the source - trust but verify
    2. 🦠 Scan downloaded files with antivirus software
    3. 🔒 Never run executable files from unknown sources
    4. 🌐 Use HTTPS URLs when possible for encrypted connections
    5. 📏 Be wary of unusually large files that could waste bandwidth
    6. 🏷️  Check file extensions match expected content types
    7. 🔐 Consider using a sandbox environment for testing
    8. 📋 Keep logs of what you download and from where
    9. 🚫 Avoid sites that look suspicious or unprofessional
    10. 🤝 Share knowledge about safe sources with the community
    
    Ubuntu teaches us: "Wisdom comes from the community sharing knowledge."
    """
    return tips

def main():
    """
    Main function embodying Ubuntu philosophy of community and sharing.
    """
    print("🌍 UBUNTU IMAGE FETCHER - 'I am because we are'")
    print("=" * 55)
    print("Welcome to our Ubuntu community image gathering tool!")
    print("This tool connects you to the global web community with respect and wisdom.")
    print("\n🔗 Try these real working URLs to test:")
    print("   • https://httpbin.org/image/jpeg")
    print("   • https://httpbin.org/image/png")
    print("   • https://picsum.photos/300/200")
    print("   • https://via.placeholder.com/400x300.png")
    print("   • https://jsonplaceholder.typicode.com/photos/1")
    
    # Initialize the fetcher
    fetcher = UbuntuImageFetcher()
    
    # Create directory
    if not fetcher.create_directory():
        return
    
    while True:
        print("\n🤝 Ubuntu Community Options:")
        print("1. Download a single image")
        print("2. Download multiple images")
        print("3. View safety wisdom for unknown sources")
        print("4. Exit and share your blessings")
        
        choice = input("\nChoose your Ubuntu path (1-4): ").strip()
        
        if choice == '1':
            url = input("🌐 Please share the image URL from our global community: ").strip()
            if url:
                fetcher.download_image(url)
            else:
                print("🤔 Ubuntu teaches us that empty paths lead nowhere.")
        
        elif choice == '2':
            print("🌍 Share multiple URLs from our global community.")
            print("Enter one URL per line. Press Enter twice when finished:")
            urls = []
            while True:
                url = input("URL: ").strip()
                if url:
                    urls.append(url)
                elif urls:  # Empty line and we have URLs
                    break
                else:
                    print("Please enter at least one URL.")
            
            if urls:
                fetcher.download_multiple_images(urls)
        
        elif choice == '3':
            print(get_safety_tips())
        
        elif choice == '4':
            print("\n🙏 Ubuntu farewell: 'May your journey be blessed with community and wisdom!'")
            print("Remember: 'A person is a person through other persons.'")
            break
        
        else:
            print("🤷 Ubuntu teaches us to choose from the paths available (1-4).")

if __name__ == "__main__":
    main()