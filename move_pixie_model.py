#!/usr/bin/env python
"""
Move pixie_model.tar from Downloads folder to project PIXIE/data/ folder.
Run this after manually downloading the file from PIXIE website.
"""

import shutil
from pathlib import Path

def move_pixie_model():
    """Move pixie_model.tar from Downloads to PIXIE/data/"""
    
    # Find the Downloads folder
    downloads_dir = Path.home() / 'Downloads'
    model_file = downloads_dir / 'pixie_model.tar'
    
    # Target location
    target_dir = Path(__file__).parent / 'PIXIE' / 'data'
    target_file = target_dir / 'pixie_model.tar'
    
    print("="*70)
    print("Moving PIXIE Model File")
    print("="*70)
    
    if not model_file.exists():
        print(f"\n✗ File not found: {model_file}")
        print("\nMake sure:")
        print("  1. You downloaded pixie_model.tar from https://pixie.is.tue.mpg.de/")
        print("  2. It's in your Downloads folder")
        print("  3. File name is exactly 'pixie_model.tar'")
        return False
    
    file_size_mb = model_file.stat().st_size / (1024 * 1024)
    print(f"\nFound: {model_file}")
    print(f"Size: {file_size_mb:.1f} MB")
    
    target_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\nMoving to: {target_file}")
    try:
        shutil.move(str(model_file), str(target_file))
        print("✓ File moved successfully!")
        
        # Verify
        if target_file.exists():
            actual_size = target_file.stat().st_size / (1024 * 1024)
            print(f"✓ Verified: {actual_size:.1f} MB at destination")
            return True
        else:
            print("✗ File not found at destination")
            return False
            
    except Exception as e:
        print(f"✗ Error moving file: {e}")
        # Try copy instead
        try:
            print("Trying copy instead...")
            shutil.copy2(str(model_file), str(target_file))
            print("✓ File copied successfully!")
            return True
        except Exception as e2:
            print(f"✗ Copy failed: {e2}")
            return False

if __name__ == "__main__":
    print()
    success = move_pixie_model()
    
    if success:
        print("\n" + "="*70)
        print("Next step: Run 'python check_requirements.py'")
        print("="*70)
