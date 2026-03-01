#!/usr/bin/env python
"""
Improved PIXIE model download with better authentication and error handling.
"""

import os
import sys
import urllib.request
import urllib.error
from pathlib import Path

def download_pixie_model_improved():
    """Download PIXIE model with improved authentication."""
    
    print("="*70)
    print("PIXIE Model Download - Improved Version")
    print("="*70)
    
    username = input("\nEnter PIXIE username/email: ").strip()
    password = input("Enter PIXIE password: ").strip()
    
    if not username or not password:
        print("✗ Username and password required!")
        return False
    
    data_dir = Path(__file__).parent / 'PIXIE' / 'data'
    data_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = data_dir / 'pixie_model.tar'
    
    print(f"\nDownloading PIXIE model to {output_file}...")
    print("This will take several minutes (~500MB)...")
    
    url = (
        'https://download.is.tue.mpg.de/download.php?'
        'domain=pixie&sfile=pixie_model.tar&resume=1'
    )
    
    try:
        # Create password manager for authentication
        password_mgr = urllib.request.HTTPPasswordMgrWithDefaultRealm()
        password_mgr.add_password(None, 'https://download.is.tue.mpg.de', username, password)
        
        # Create auth handler
        auth_handler = urllib.request.HTTPBasicAuthHandler(password_mgr)
        opener = urllib.request.build_opener(auth_handler)
        
        # POST data
        post_data = f"username={username}&password={password}".encode('utf-8')
        
        request = urllib.request.Request(
            url,
            data=post_data,
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
        )
        
        print("Sending authentication request...")
        with urllib.request.urlopen(request, timeout=30) as response:
            # Check if we got a valid response
            content_type = response.headers.get('content-type', '')
            content_length = response.headers.get('content-length', '0')
            
            print(f"Response type: {content_type}")
            print(f"Content size: {content_length} bytes")
            
            # Check if it's HTML (error page)
            if 'html' in content_type.lower():
                print("✗ Server returned HTML (authentication likely failed)")
                print("\nPossible issues:")
                print("  1. Invalid username/password")
                print("  2. Account not registered at https://pixie.is.tue.mpg.de/")
                print("  3. Server might be down")
                return False
            
            # Download the file
            total_size = int(content_length) if content_length else 0
            with open(output_file, 'wb') as f:
                downloaded = 0
                while True:
                    chunk = response.read(16384)
                    if not chunk:
                        break
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        progress = (downloaded / total_size) * 100
                        print(f"Progress: {progress:.1f}% ({downloaded/(1024*1024):.1f} MB)", end='\r')
        
        file_size = output_file.stat().st_size
        file_size_mb = file_size / (1024 * 1024)
        
        print(f"\n✓ Downloaded successfully ({file_size_mb:.1f} MB)")
        
        # Verify it's a tar file
        if not output_file.read_bytes().startswith(b'ustar'):
            print(f"\n⚠ Warning: File might not be a valid tar file (size: {file_size_mb:.1f} MB)")
            print("Expected size is typically 400-600 MB")
            response = input("Continue with extraction anyway? (y/n): ").strip().lower()
            if response != 'y':
                print("Download cancelled.")
                return False
        
        return True
        
    except urllib.error.HTTPError as e:
        print(f"\n✗ HTTP Error {e.code}: {e.reason}")
        print("\nCommon causes:")
        print("  - 403 Forbidden: Invalid credentials")
        print("  - 404 Not Found: File or server issue")
        print("  - 401 Unauthorized: Authentication failed")
        return False
        
    except urllib.error.URLError as e:
        print(f"\n✗ Connection Error: {e.reason}")
        print("Check your internet connection and firewall settings.")
        return False
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        return False

if __name__ == "__main__":
    print("\n" + "="*70)
    print("PIXIE Model Download Tool")
    print("="*70)
    print("\nThis will download the PIXIE pretrained model (~500MB)")
    print("\nYou need:")
    print("  1. PIXIE account at https://pixie.is.tue.mpg.de/")
    print("  2. Valid username and password")
    print("  3. Good internet connection (~10 minutes for 500MB)")
    
    response = input("\nProceed? (y/n): ").strip().lower()
    if response == 'y':
        success = download_pixie_model_improved()
        if success:
            print("\n✓ Download complete!")
            print("Run 'python check_requirements.py' to verify setup.")
            sys.exit(0)
        else:
            print("\n✗ Download failed")
            print("\nAs an alternative, you can:")
            print("  1. Visit: https://pixie.is.tue.mpg.de/")
            print("  2. Login with your account")
            print("  3. Download pixie_model.tar manually")
            print("  4. Extract to: PIXIE/data/ folder")
            sys.exit(1)
    else:
        print("Cancelled.")
        sys.exit(1)
