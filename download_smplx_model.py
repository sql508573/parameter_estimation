#!/usr/bin/env python
"""
Helper script to manage SMPLX model downloads
Requires registration first at https://smpl-x.is.tue.mpg.de/
"""

import os
import sys
from pathlib import Path

def download_smplx_model():
    """
    Download SMPLX model from official server.
    Requires SMPL-X registration credentials.
    """
    import urllib.request
    import urllib.parse
    
    username = input("Enter SMPL-X username: ")
    password = input("Enter SMPL-X password: ")
    
    # URL encode credentials
    username_encoded = urllib.parse.quote(username)
    password_encoded = urllib.parse.quote(password)
    
    url = (
        'https://download.is.tue.mpg.de/download.php?domain=smplx&'
        'sfile=SMPLX_NEUTRAL_2020.npz&resume=1'
    )
    
    output_dir = Path(__file__).parent / 'PIXIE' / 'data'
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / 'SMPLX_NEUTRAL_2020.npz'
    
    print(f"Downloading SMPLX model to {output_file}...")
    print("This may take several minutes...")
    
    # Prepare POST data
    post_data = f"username={username_encoded}&password={password_encoded}".encode('utf-8')
    
    try:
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
                    chunk = response.read(8192)
                    if not chunk:
                        break
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        progress = (downloaded / total_size) * 100
                        print(f"Progress: {progress:.1f}%", end='\r')
        
        print(f"\n✓ Successfully downloaded SMPLX model to {output_file}")
        return True
        
    except Exception as e:
        print(f"✗ Download failed: {e}")
        print("Please download manually from https://smpl-x.is.tue.mpg.de/")
        return False

def check_smplx_model():
    """Check if SMPLX model exists."""
    model_path = Path(__file__).parent / 'PIXIE' / 'data' / 'SMPLX_NEUTRAL_2020.npz'
    if model_path.exists():
        size_mb = model_path.stat().st_size / (1024 * 1024)
        print(f"✓ SMPLX model found: {model_path} ({size_mb:.1f} MB)")
        return True
    else:
        print(f"✗ SMPLX model not found: {model_path}")
        return False

if __name__ == "__main__":
    print("="*60)
    print("SMPL-X Model Manager")
    print("="*60)
    
    if check_smplx_model():
        print("\nModel is ready to use!")
        sys.exit(0)
    
    print("\nThe SMPLX model file is missing.")
    print("You need to download it from: https://smpl-x.is.tue.mpg.de/")
    print("\nOptions:")
    print("1. Download manually and save to PIXIE/data/SMPLX_NEUTRAL_2020.npz")
    print("2. Run this script with your credentials to auto-download")
    
    response = input("\nAutomatic download? (y/n): ").strip().lower()
    if response == 'y':
        download_smplx_model()
    else:
        print("\nPlease download the model manually from:")
        print("https://smpl-x.is.tue.mpg.de/ -> Download the 2020 NEUTRAL model")
        print(f"Save it to: PIXIE/data/SMPLX_NEUTRAL_2020.npz")
