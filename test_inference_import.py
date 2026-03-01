#!/usr/bin/env python
"""Test inference module import"""
import sys
from pathlib import Path

try:
    from core.inference import SMPLXPredictor
    print('✓ SMPLXPredictor imported successfully!')
except ImportError as e:
    print(f'✗ Import failed: {e}')
    import traceback
    traceback.print_exc()
