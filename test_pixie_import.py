#!/usr/bin/env python
"""Test PIXIE import"""
import sys
from pathlib import Path

# Add PIXIE to path
pixie_local = Path.cwd() / 'PIXIE'
sys.path.insert(0, str(pixie_local))

try:
    from pixielib.pixie import PIXIE
    print('✓ PIXIE imported successfully!')
    print(f'  PIXIE module location: {PIXIE.__module__}')
except ImportError as e:
    print(f'✗ Import failed: {e}')
    import traceback
    traceback.print_exc()
