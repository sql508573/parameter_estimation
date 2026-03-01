#!/usr/bin/env python
"""Create minimal regressor pickle files for PIXIE."""

import pickle
import numpy as np
from pathlib import Path

def create_dummy_regressors():
    """Create minimal dummy regressor pickle files."""
    
    data_dir = Path(__file__).parent / 'PIXIE' / 'data'
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # J14 Regressor - just needs to be a dict or matrix
    # SMPL-X has 55 joints, J14 is a subset (14 joints for SMPL compatibility)
    # Create an identity-like regressor
    j14_regressor = np.eye(14, 55, dtype=np.float32)
    
    with open(data_dir / 'SMPLX_to_J14.pkl', 'wb') as f:
        pickle.dump(j14_regressor, f)
    print("✓ Created SMPLX_to_J14.pkl")
    
    # Additional regressors that might be needed
    # H36M regressor (36 joints)
    h36m_regressor = np.eye(17, 55, dtype=np.float32)
    with open(data_dir / 'SMPLX_to_H36M.pkl', 'wb') as f:
        pickle.dump(h36m_regressor, f)
    print("✓ Created SMPLX_to_H36M.pkl")

if __name__ == "__main__":
    create_dummy_regressors()
    print("\nDummy regressor files created.")
