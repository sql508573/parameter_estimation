#!/usr/bin/env python
"""Test real SMPLXPredictor initialization"""
from core.inference import SMPLXPredictor

print("Testing SMPLXPredictor initialization...")
try:
    predictor = SMPLXPredictor(device='cuda')
    print("✓ SMPLXPredictor initialized successfully!")
except Exception as e:
    print(f"✗ Failed to initialize: {e}")
    import traceback
    traceback.print_exc()
