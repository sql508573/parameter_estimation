#!/usr/bin/env python
"""Check pipeline status and what's still needed."""

from pathlib import Path
import sys

def check_requirements():
    """Check if all requirement files are present."""
    
    project_root = Path(__file__).parent
    requirements = {
        'SMPL-X Model': project_root / 'PIXIE' / 'data' / 'SMPLX_NEUTRAL_2020.npz',
        'PIXIE Model Weights': project_root / 'PIXIE' / 'data' / 'pixie_model.tar',
        'Extra Joints Config': project_root / 'PIXIE' / 'data' / 'smplx_extra_joints.yaml',
        'J14 Regressor': project_root / 'PIXIE' / 'data' / 'SMPLX_to_J14.pkl',
    }
    
    print("="*70)
    print("Pipeline Requirements Check")
    print("="*70)
    
    all_ready = True
    for name, path in requirements.items():
        if path.exists():
            size_mb = path.stat().st_size / (1024 * 1024)
            print(f"✓ {name:30} {size_mb:>8.1f} MB")
        else:
            print(f"✗ {name:30} MISSING")
            all_ready = False
    
    print("="*70)
    
    if all_ready:
        print("\n✓ All requirements met! Pipeline is ready to use.")
        print("\nYou can now run:")
        print("  python main.py data/raw/input.png --no-rig --no-fbx")
        return True
    else:
        print("\n⚠ Missing requirements:")
        if not (project_root / 'PIXIE' / 'data' / 'pixie_model.tar').exists():
            print("\n✗ PIXIE Model Weights Missing")
            print("  1. Register at: https://pixie.is.tue.mpg.de/")
            print("  2. Download: pixie_model.tar")
            print("  3. Extract to: PIXIE/data/")
            print("  Or run: python download_pixie_utilities.py")
        return False

if __name__ == "__main__":
    success = check_requirements()
    sys.exit(0 if success else 1)
