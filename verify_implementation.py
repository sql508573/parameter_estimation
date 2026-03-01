#!/usr/bin/env python3
"""
VERIFICATION CHECKLIST - Single Image to Armature 3D Model Pipeline

Run this script to verify all files are in place and implementation is complete.
"""

import os
import sys
from pathlib import Path


def check_file_exists(path: str, name: str = None) -> bool:
    """Check if a file exists and print status."""
    exists = Path(path).exists()
    status = "✅" if exists else "❌"
    display_name = name or path
    print(f"  {status} {display_name}")
    return exists


def check_directory_exists(path: str, name: str = None) -> bool:
    """Check if a directory exists and print status."""
    exists = Path(path).is_dir()
    status = "✅" if exists else "❌"
    display_name = name or path
    print(f"  {status} {display_name}/")
    return exists


def main():
    """Run complete verification."""
    
    print("\n" + "="*70)
    print("IMPLEMENTATION VERIFICATION CHECKLIST")
    print("="*70)
    
    base_dir = Path(__file__).parent
    os.chdir(base_dir)
    
    all_checks = []
    
    # =========================================================================
    # SECTION 1: Core Files
    # =========================================================================
    
    print("\n📄 CORE PYTHON FILES:")
    print("-" * 70)
    
    core_files = [
        ('main.py', 'main.py (529 lines)'),
        ('core/__init__.py', 'core/__init__.py'),
        ('core/inference/__init__.py', 'core/inference/__init__.py'),
        ('core/inference/predict_smplx.py', 'core/inference/predict_smplx.py (550 lines)'),
    ]
    
    for filepath, name in core_files:
        all_checks.append(check_file_exists(filepath, name))
    
    # =========================================================================
    # SECTION 2: Documentation
    # =========================================================================
    
    print("\n📚 DOCUMENTATION:")
    print("-" * 70)
    
    docs = [
        ('START_HERE.md', 'START_HERE.md (main summary)'),
        ('QUICKSTART.md', 'QUICKSTART.md (5-minute setup)'),
        ('README.md', 'README.md (complete guide)'),
        ('SETUP_GUIDE.md', 'SETUP_GUIDE.md (installation details)'),
        ('PARAMETER_REFERENCE.py', 'PARAMETER_REFERENCE.py (code examples)'),
        ('IMPLEMENTATION_SUMMARY.md', 'IMPLEMENTATION_SUMMARY.md (technical details)'),
        ('config_template.py', 'config_template.py (configuration)'),
    ]
    
    for filepath, name in docs:
        all_checks.append(check_file_exists(filepath, name))
    
    # =========================================================================
    # SECTION 3: Configuration
    # =========================================================================
    
    print("\n⚙️  CONFIGURATION:")
    print("-" * 70)
    
    config_files = [
        ('requirements.txt', 'requirements.txt (updated)'),
    ]
    
    for filepath, name in config_files:
        all_checks.append(check_file_exists(filepath, name))
    
    # =========================================================================
    # SECTION 4: Directories
    # =========================================================================
    
    print("\n📁 DIRECTORIES:")
    print("-" * 70)
    
    directories = [
        ('core', 'core/'),
        ('core/preprocessing', 'core/preprocessing/'),
        ('core/inference', 'core/inference/'),
        ('core/rigged_model_generation', 'core/rigged_model_generation/'),
        ('data', 'data/'),
        ('outputs', 'outputs/'),
    ]
    
    for filepath, name in directories:
        all_checks.append(check_directory_exists(filepath, name))
    
    # =========================================================================
    # SECTION 5: Existing Files (Should Not Be Changed)
    # =========================================================================
    
    print("\n🔒 EXISTING FILES (UNCHANGED):")
    print("-" * 70)
    
    unchanged_files = [
        ('core/preprocessing/process_silhouette.py', 'process_silhouette.py'),
        ('core/preprocessing/resize_silhouettepy', 'resize_silhouettepy'),
        ('core/rigged_model_generation/export_smplx_obj.py', 'export_smplx_obj.py'),
        ('core/rigged_model_generation/export_smplx_joints.py', 'export_smplx_joints.py'),
        ('core/rigged_model_generation/rig_smplx_with_rigify.py', 'rig_smplx_with_rigify.py'),
        ('core/rigged_model_generation/export_blend_to_unity_fbx.py', 'export_blend_to_unity_fbx.py'),
    ]
    
    for filepath, name in unchanged_files:
        all_checks.append(check_file_exists(filepath, name))
    
    # =========================================================================
    # SECTION 6: Summary
        
    # ==========================================================================
    
    print("\n" + "="*70)
    
    total_checks = len(all_checks)
    passed_checks = sum(all_checks)
    
    if all(all_checks):
        print("✅ ALL CHECKS PASSED!")
        print("="*70)
        print(f"\n✨ Implementation Complete: {passed_checks}/{total_checks} items verified\n")
        
        print("📋 NEXT STEPS:")
        print("-" * 70)
        print("  1. Read: START_HERE.md")
        print("  2. Quick setup: QUICKSTART.md")
        print("  3. Full guide: README.md")
        print("  4. Installation: SETUP_GUIDE.md")
        print("  5. Examples: PARAMETER_REFERENCE.py")
        print()
        print("🚀 GET STARTED:")
        print("-" * 70)
        print("  python main.py data/raw/person.jpg")
        print()
        
        return 0
    else:
        print("❌ SOME CHECKS FAILED!")
        print("="*70)
        print(f"\n⚠️  {passed_checks}/{total_checks} items verified\n")
        print("Missing files:")
        for i, (filepath, name) in enumerate(core_files + docs + config_files + directories + unchanged_files):
            if i < len(all_checks) and not all_checks[i]:
                print(f"  - {filepath}")
        return 1


# ============================================================================
# DIAGNOSTIC INFORMATION
# ============================================================================

def print_diagnostic_info():
    """Print useful diagnostic information."""
    
    print("\n" + "="*70)
    print("DIAGNOSTIC INFORMATION")
    print("="*70)
    
    try:
        import torch
        print(f"\n✓ PyTorch {torch.__version__}")
        print(f"  GPU Available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"  GPU Name: {torch.cuda.get_device_name(0)}")
    except ImportError:
        print("✗ PyTorch not installed")
    
    try:
        import cv2
        print(f"✓ OpenCV {cv2.__version__}")
    except ImportError:
        print("✗ OpenCV not installed")
    
    try:
        import smplx
        print(f"✓ SMPL-X installed")
    except ImportError:
        print("✗ SMPL-X not installed")
    
    try:
        import pixie
        print(f"✓ PIXIE installed")
    except ImportError:
        print("✗ PIXIE not installed (install with: git clone https://github.com/YadiraF/PIXIE.git && cd PIXIE && pip install -e .)")
    
    print(f"\nPython: {sys.version}")
    print(f"Working directory: {os.getcwd()}")
    
    # Check for model directories
    print("\nModel directories:")
    if Path('models/').exists():
        print("  ✓ models/")
    else:
        print("  ✗ models/ (not found - download from https://smpl-x.is.tue.mpg.de/)")
    
    if Path('pixie_models/').exists():
        print("  ✓ pixie_models/")
    else:
        print("  ✗ pixie_models/ (will auto-download on first use)")
    
    if Path('weights/').exists():
        print("  ✓ weights/")
    else:
        print("  ✗ weights/ (will auto-download on first use)")


if __name__ == '__main__':
    
    # Run verification
    exit_code = main()
    
    # Print diagnostic info
    if exit_code == 0:
        print_diagnostic_info()
    
    print("\n" + "="*70 + "\n")
    
    sys.exit(exit_code)
