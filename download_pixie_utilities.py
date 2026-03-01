#!/usr/bin/env python
"""
Download PIXIE utilities and models.
Requires PIXIE registration at https://pixie.is.tue.mpg.de/
"""

import os
import sys
import urllib.request
import urllib.parse
from pathlib import Path
import tarfile
import zipfile

def download_pixie_utilities():
    """Download PIXIE utilities (utilities.zip and pixie_model.tar)."""
    
    username = input("Enter PIXIE username: ").strip()
    password = input("Enter PIXIE password: ").strip()
    
    if not username or not password:
        print("Username and password required!")
        return False
    
    # URL encode credentials
    username_enc = urllib.parse.quote(username)
    password_enc = urllib.parse.quote(password)
    
    data_dir = Path(__file__).parent / 'PIXIE' / 'data'
    data_dir.mkdir(parents=True, exist_ok=True)
    
    files = [
        ('utilities.zip', 'utilities'),
        ('pixie_model.tar', 'pixie_model'),
    ]
    
    for filename, display_name in files:
        url = (f'https://download.is.tue.mpg.de/download.php?'
               f'domain=pixie&sfile={filename}&resume=1')
        
        output_file = data_dir / filename
        
        print(f"\nDownloading {display_name}...")
        print(f"URL: {url}")
        
        try:
            post_data = f"username={username_enc}&password={password_enc}".encode('utf-8')
            request = urllib.request.Request(
                url,
                data=post_data,
                headers={'User-Agent': 'Mozilla/5.0'}
            )
            
            with urllib.request.urlopen(request) as response:
                total_size = int(response.headers.get('content-length', 0))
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
                            print(f"  {display_name}: {progress:.1f}%", end='\r')
            
            print(f"  ✓ Downloaded {filename}")
            
            # Extract files
            if filename.endswith('.zip'):
                print(f"  Extracting {filename}...")
                with zipfile.ZipFile(output_file, 'r') as zf:
                    zf.extractall(data_dir)
                print(f"  ✓ Extracted {filename}")
            elif filename.endswith('.tar'):
                print(f"  Extracting {filename}...")
                with tarfile.open(output_file, 'r') as tf:
                    tf.extractall(data_dir)
                print(f"  ✓ Extracted {filename}")
        
        except Exception as e:
            print(f"\n✗ Download failed: {e}")
            return False
    
    print("\n✓ All PIXIE utilities downloaded successfully!")
    return True

if __name__ == "__main__":
    print("="*60)
    print("PIXIE Utilities Download Manager")
    print("="*60)
    print("\nThis will download:")
    print("  - utilities.zip (contains extra joints config, regressors, etc.)")
    print("  - pixie_model.tar (PIXIE pretrained model)")
    print("\nNote: Requires PIXIE account registration at:")
    print("  https://pixie.is.tue.mpg.de/")
    
    response = input("\nProceed with download? (y/n): ").strip().lower()
    if response == 'y':
        download_pixie_utilities()
    else:
        print("Cancelled.")
