#!/usr/bin/env python3
"""
Quick Reference: SMPL-X Parameter Usage Guide

This script demonstrates how to use the SMPL-X parameters from the pipeline
in various scenarios (mesh generation, animation, etc.).
"""

import json
import numpy as np
import torch
import smplx
from pathlib import Path


# ============================================================================
# EXAMPLE 1: Load Parameters and Generate Mesh
# ============================================================================

def example_load_and_generate_mesh():
    """Load predicted parameters and generate a 3D mesh."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Load Parameters and Generate Mesh")
    print("="*70)
    
    # Load parameters from JSON
    with open('outputs/params.json', 'r') as f:
        params = json.load(f)
    
    # Initialize SMPL-X model
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = smplx.create(
        'models/',
        model_type='smplx',
        gender=params['gender'],
        batch_size=1
    ).to(device)
    
    # Convert parameters to torch tensors
    betas = torch.tensor([params['betas']], dtype=torch.float32).to(device)
    global_orient = torch.tensor([params['global_orient']], dtype=torch.float32).to(device)
    body_pose = torch.tensor([params['body_pose']], dtype=torch.float32).to(device)
    left_hand_pose = torch.tensor([params['left_hand_pose']], dtype=torch.float32).to(device)
    right_hand_pose = torch.tensor([params['right_hand_pose']], dtype=torch.float32).to(device)
    jaw_pose = torch.tensor([params['jaw_pose']], dtype=torch.float32).to(device)
    expression = torch.tensor([params['expression']], dtype=torch.float32).to(device)
    transl = torch.tensor([params['transl']], dtype=torch.float32).to(device)
    
    # Generate mesh
    output = model(
        betas=betas,
        global_orient=global_orient,
        body_pose=body_pose,
        left_hand_pose=left_hand_pose,
        right_hand_pose=right_hand_pose,
        jaw_pose=jaw_pose,
        expression=expression,
        transl=transl,
        return_verts=True,
        return_full_pose=False
    )
    
    vertices = output.vertices.detach().cpu().numpy()[0]
    faces = model.faces
    
    print(f"✓ Generated mesh with {len(vertices)} vertices and {len(faces)} faces")
    print(f"✓ Gender: {params['gender']}")
    print(f"✓ Shape parameters (betas): {len(params['betas'])}")
    print(f"✓ Body joints: {len(params['body_pose']) // 3}")
    
    return vertices, faces, output


# ============================================================================
# EXAMPLE 2: Interpolate Between Two Poses (Animation)
# ============================================================================

def example_interpolate_poses():
    """Interpolate between two poses for smooth animation."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Interpolate Between Two Poses")
    print("="*70)
    
    # Load two parameter files
    with open('outputs/params.json', 'r') as f:
        params1 = json.load(f)
    with open('outputs/params2.json', 'r') as f:
        params2 = json.load(f)
    
    # Interpolate between poses
    n_frames = 30  # Total frames in transition
    
    interpolated_poses = []
    for t in np.linspace(0, 1, n_frames):
        # Interpolate body pose
        interp_pose = {
            'body_pose': [
                p1 * (1 - t) + p2 * t
                for p1, p2 in zip(params1['body_pose'], params2['body_pose'])
            ],
            # Interpolate expression
            'expression': [
                e1 * (1 - t) + e2 * t
                for e1, e2 in zip(params1['expression'], params2['expression'])
            ],
            # Keep other params from first frame (or interpolate if needed)
            'betas': params1['betas'],
            'global_orient': params1['global_orient'],
            'left_hand_pose': params1['left_hand_pose'],
            'right_hand_pose': params1['right_hand_pose'],
            'jaw_pose': params1['jaw_pose'],
            'transl': params1['transl'],
            'gender': params1['gender']
        }
        interpolated_poses.append(interp_pose)
    
    print(f"✓ Created {len(interpolated_poses)} interpolated frames")
    print(f"✓ Frame 0: {interpolated_poses[0]['expression'][:3]}")
    print(f"✓ Frame {n_frames-1}: {interpolated_poses[-1]['expression'][:3]}")


# ============================================================================
# EXAMPLE 3: Modify Parameters (e.g., Change Body Shape)
# ============================================================================

def example_modify_parameters():
    """Load parameters and modify them (e.g., make thinner/fatter)."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Modify Parameters (Change Body Shape)")
    print("="*70)
    
    with open('outputs/params.json', 'r') as f:
        params = json.load(f)
    
    # Original betas
    print(f"Original betas: {params['betas'][:5]}...")  # First 5
    
    # Modify shape
    params['betas'] = [
        b * 0.8 for b in params['betas']  # Make 20% less extreme
    ]
    print(f"Modified betas: {params['betas'][:5]}...")
    
    # Change expression (e.g., smile)
    params['expression'][10] = 0.5  # Increase smile parameter
    print(f"Added smile expression: {params['expression'][10]}")
    
    # Save modified parameters
    output_path = 'outputs/params_modified.json'
    with open(output_path, 'w') as f:
        json.dump(params, f, indent=4)
    
    print(f"✓ Saved modified parameters to {output_path}")


# ============================================================================
# EXAMPLE 4: Extract Joint Positions (Forward Kinematics)
# ============================================================================

def example_extract_joint_positions():
    """Extract 3D joint positions from SMPL-X output."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Extract Joint Positions")
    print("="*70)
    
    with open('outputs/params.json', 'r') as f:
        params = json.load(f)
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = smplx.create('models/', model_type='smplx', gender=params['gender']).to(device)
    
    # Convert to tensors
    betas = torch.tensor([params['betas']], dtype=torch.float32).to(device)
    body_pose = torch.tensor([params['body_pose']], dtype=torch.float32).to(device)
    global_orient = torch.tensor([params['global_orient']], dtype=torch.float32).to(device)
    
    # Get joints
    output = model(
        betas=betas,
        global_orient=global_orient,
        body_pose=body_pose,
        return_verts=False,
        return_joints=True
    )
    
    joints = output.joints[0].detach().cpu().numpy()  # Shape: (n_joints, 3)
    
    print(f"✓ Extracted {len(joints)} joint positions")
    print(f"✓ Pelvis position: {joints[0]}")
    print(f"✓ Head position: {joints[15]}")
    print(f"✓ Left wrist position: {joints[20]}")
    
    # Save as JSON
    joints_dict = {
        f"joint_{i}": [float(x) for x in joint]
        for i, joint in enumerate(joints)
    }
    
    with open('outputs/joint_positions.json', 'w') as f:
        json.dump(joints_dict, f, indent=4)
    
    print(f"✓ Saved joint positions to outputs/joint_positions.json")


# ============================================================================
# EXAMPLE 5: Generate Multiple Variants (Different Shapes)
# ============================================================================

def example_generate_shape_variants():
    """Generate multiple body shapes (e.g., for crowdsourcing/variety)."""
    print("\n" + "="*70)
    print("EXAMPLE 5: Generate Shape Variants")
    print("="*70)
    
    with open('outputs/params.json', 'r') as f:
        base_params = json.load(f)
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = smplx.create('models/', model_type='smplx', gender=base_params['gender']).to(device)
    
    variants = []
    
    # Generate 5 variants with different (but similar) betas
    for i in range(5):
        variant = base_params.copy()
        
        # Slightly perturb betas
        variant['betas'] = [
            b + np.random.randn() * 0.2  # Add Gaussian noise
            for b in base_params['betas']
        ]
        
        # Perturb expression slightly
        variant['expression'] = [
            e + np.random.randn() * 0.1
            for e in base_params['expression']
        ]
        
        variants.append(variant)
        
        # Save variant
        variant_path = f'outputs/variant_{i:02d}.json'
        with open(variant_path, 'w') as f:
            json.dump(variant, f, indent=4)
        
        print(f"✓ Generated variant {i}: {variant_path}")
    
    print(f"✓ Created {len(variants)} shape variants")


# ============================================================================
# EXAMPLE 6: Validate Parameter Format
# ============================================================================

def example_validate_parameters():
    """Validate that parameters have correct format and shapes."""
    print("\n" + "="*70)
    print("EXAMPLE 6: Validate Parameter Format")
    print("="*70)
    
    with open('outputs/params.json', 'r') as f:
        params = json.load(f)
    
    # Define expected shapes
    expected = {
        'betas': 10,
        'expression': 10,
        'jaw_pose': 3,
        'global_orient': 3,
        'body_pose': 63,  # 21 joints × 3
        'left_hand_pose': (15, 45),  # Can be either format
        'right_hand_pose': (15, 45),
        'transl': 3,
        'gender': str
    }
    
    print("Validating parameters...")
    errors = []
    
    for key, expected_shape in expected.items():
        if key not in params:
            errors.append(f"Missing key: {key}")
            continue
        
        actual = params[key]
        
        if key == 'gender':
            if not isinstance(actual, str):
                errors.append(f"{key}: expected str, got {type(actual)}")
        else:
            if not isinstance(actual, list):
                errors.append(f"{key}: expected list, got {type(actual)}")
            elif isinstance(expected_shape, tuple):
                if len(actual) not in expected_shape:
                    errors.append(f"{key}: expected {expected_shape}, got {len(actual)}")
            else:
                if len(actual) != expected_shape:
                    errors.append(f"{key}: expected {expected_shape}, got {len(actual)}")
    
    if errors:
        print("✗ Validation FAILED:")
        for error in errors:
            print(f"  - {error}")
    else:
        print("✓ All parameters valid!")
        print(f"✓ Gender: {params['gender']}")
        print(f"✓ Body shape: {len(params['betas'])} PCA coefficients")
        print(f"✓ Pose: {len(params['body_pose'])} axis-angle values")


# ============================================================================
# PARAMETER REFERENCE
# ============================================================================

PARAMETER_REFERENCE = """
SMPL-X PARAMETER REFERENCE
==========================

Parameter          Shape   Description                          Range
─────────────────────────────────────────────────────────────────────────
betas              (10,)   Body shape (PCA coefficients)        [-2, +2]
expression         (10,)   Facial expression                    [-1, +1]
jaw_pose           (3,)    Jaw rotation (axis-angle)            [-π, +π]
body_pose          (63,)   21 body joints (axis-angle)          [-π, +π]
left_hand_pose     (45,)   15 hand joints (axis-angle)          [-π, +π]
right_hand_pose    (45,)   15 hand joints (axis-angle)          [-π, +π]
global_orient      (3,)    Global rotation (axis-angle)         [-π, +π]
transl             (3,)    Translation (meters)                 [-∞, +∞]
gender             (str)   'male', 'female', or 'neutral'       -

JOINT ORDER (body_pose indices):
0:  pelvis          →  21: left_elbow      →  42: right_hip
1:  left_hip        →  22: left_wrist      →  43: right_knee
2:  right_hip       →  23: jaw             →  44: right_ankle
3:  spine1          →  24: neck            →  45: left_foot
4:  left_knee       →  25: head            →  46: right_foot
5:  right_knee      →  26: left_collar     →  47: left_foot_toe
6:  spine2          →  27: right_collar    →  48: right_foot_toe
7:  left_ankle      →  28: left_shoulder   →  49: left_thumb
8:  right_ankle     →  29: right_shoulder  →  50: right_thumb
9:  spine3          →  30: left_elbow      →  ... (more finger joints)
10: left_breast     →  31: right_elbow
... (more joints)

AXIS-ANGLE REPRESENTATION:
- 3-element vector [wx, wy, wz] where:
  - magnitude = rotation angle (radians)
  - direction = rotation axis (unit vector)
- Example: [0.1, 0, 0] = 0.1 radian rotation around X-axis

TYPICAL VALUE RANGES (in practice):
- betas:      [-2 to +2] (extreme shapes outside this range)
- expression: [-0.5 to +0.5] (values > 1 appear unnatural)
- pose:       [-1 to +1] (close to identity for neutral poses)
- jaw_pose:   [-0.3 to +0.3] (limited jaw mobility)
"""

print(PARAMETER_REFERENCE)


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    """Run all examples (comment out as needed)."""
    
    print("\n" + "="*70)
    print("SMPL-X Parameter Usage Examples")
    print("="*70)
    
    # Uncomment examples to run:
    
    # example_load_and_generate_mesh()
    # example_interpolate_poses()
    # example_modify_parameters()
    # example_extract_joint_positions()
    # example_generate_shape_variants()
    example_validate_parameters()
    
    print("\n" + "="*70)
    print("Examples complete!")
    print("="*70 + "\n")
