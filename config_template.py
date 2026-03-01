#!/usr/bin/env python3
"""
Configuration Template for Single Image to Armature 3D Model Pipeline

Copy this file, configure it for your environment, and use it to customize
pipeline behavior without modifying main.py.

Usage:
    python main.py <image> --config config.py
"""

# ============================================================================
# PATH CONFIGURATION
# ============================================================================

# Base directories
DATA_DIR = 'data/'                          # Input images directory
OUTPUT_DIR = 'outputs/'                     # Output files directory
PIXIE_MODEL_DIR = 'pixie_models/'           # PIXIE model weights
SMPLX_MODEL_DIR = 'models/'                 # SMPL-X model weights
WEIGHT_DIR = 'weights/'                     # YOLOv8 weights

# Specific file paths
YOLO_MODEL_PATH = f'{WEIGHT_DIR}yolov8n.pt'

# For Blender (if installed)
BLENDER_EXECUTABLE = None  # Auto-detect, or specify: '/path/to/blender'
BLENDER_PYTHON_SCRIPT_DIR = 'core/rigged_model_generation/'


# ============================================================================
# MODEL CONFIGURATION
# ============================================================================

# SMPL-X model type
SMPLX_MODEL_TYPE = 'smplx'  # 'smplx', 'smpl'

# Default gender (can be overridden per-image)
DEFAULT_GENDER = 'neutral'  # 'male', 'female', or 'neutral'

# SMPL-X parameters to use
USE_SHAPE = True            # Body shape (betas)
USE_POSE = True             # Body pose parameters
USE_EXPRESSION = True       # Facial expression
USE_HAND_POSE = True        # Hand pose details

# Hand pose format
HAND_POSE_FORMAT = 'axis-angle'  # 'axis-angle' (45 floats) or 'pca' (15 floats)


# ============================================================================
# PROCESSING CONFIGURATION
# ============================================================================

# Image preprocessing
QUALITY_ENHANCEMENT = True   # Apply CLAHE histogram equalization
QUALITY_CLAHE_CLIP = 3.0    # CLAHE clip limit
QUALITY_CLAHE_TILE = (8, 8) # CLAHE tile size

# Person detection (YOLO)
DETECTION_CONFIDENCE = 0.5  # Confidence threshold for YOLO
DETECTION_IOU = 0.45        # IOU threshold for YOLO

# Cropping
AUTO_CROP = True            # Automatically crop to detected person
CROP_MARGIN = 30            # Pixels to add around detected person
CROP_PRESERVE_ASPECT = True # Keep aspect ratio when cropping

# Background removal
BACKGROUND_REMOVAL_METHOD = 'grabcut'  # 'grabcut' or 'mediapipe'
GRABCUT_ITERATIONS = 5       # GrabCut iterations
MORPH_KERNEL_SIZE = (5, 5)   # Morphology kernel for mask cleaning


# ============================================================================
# INFERENCE CONFIGURATION
# ============================================================================

# Computational device
DEVICE = 'auto'              # 'auto' (GPU if available), 'cuda', or 'cpu'
FORCE_CPU = False            # Force CPU even if GPU available
USE_HALF_PRECISION = False   # Use FP16 for faster inference (less accurate)
BATCH_SIZE = 1               # Batch size for inference

# Model loading
AUTO_DOWNLOAD_MODELS = True  # Auto-download PIXIE models if not present
PIXIE_CACHE_DIR = None       # Where to cache PIXIE models (None = default)

# Inference parameters
PIXIE_USE_FACE = True        # Predict face parameters
PIXIE_USE_BODY = True        # Predict body parameters
PIXIE_CORRECTION_SHAPE = True  # Use pose-corrective shape blendshapes


# ============================================================================
# BLENDER CONFIGURATION
# ============================================================================

# Rigging
USE_RIGIFY = True            # Use Blender Rigify for armature generation
RIGIFY_FACE_BONES = False    # Include face bones in rig (recommended: False)
RIGIFY_FINGER_BONES = False  # Detailed finger bones (recommended: False)
RIGIFY_DEFORM_ONLY = True    # Export only deform bones (no control bones)

# Mesh handling
SEPARATE_MESH_ISLANDS = True # Separate head, hands, eyes into pieces
SMART_ISLAND_SKINNING = True # Auto-assign islands to correct bones
ISLAND_MERGE_THRESHOLD = 50  # Verts to merge tiny islands

# Export format
FBX_AXIS_FORWARD = '-Z'      # Forward axis: '-Y', '-Z', 'Y', 'Z'
FBX_AXIS_UP = 'Y'            # Up axis: 'X', 'Y', 'Z'
FBX_SCALE = 1.0              # Scale factor for FBX
EXPORT_ARMATURE_ONLY = False # Export only rig (no mesh)
EXPORT_MESH_ONLY = False     # Export only mesh (no rig)
APPLY_MODIFIERS = True       # Bake modifiers before export


# ============================================================================
# VALIDATION CONFIGURATION
# ============================================================================

# Parameter validation
VALIDATE_PARAMS = True       # Check parameter format after inference
MIN_PARAM_VALUES = {
    'betas': 10,
    'expression': 10,
    'body_pose': 63,
    'left_hand_pose': 15,
    'right_hand_pose': 15,
}

# Image validation
MIN_IMAGE_SIZE = (256, 256)  # Minimum image dimensions
MAX_IMAGE_SIZE = (4096, 4096) # Maximum image dimensions
ACCEPTED_FORMATS = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')


# ============================================================================
# LOGGING AND DEBUGGING
# ============================================================================

# Logging level: 'DEBUG', 'INFO', 'WARNING', 'ERROR'
LOG_LEVEL = 'INFO'

# Save intermediate outputs
SAVE_PREPROCESSING_STEPS = True  # Save quality, detection, cropping results
SAVE_MODEL_INPUT = False         # Save preprocessed input to PIXIE
SAVE_INFERENCE_TIMING = True     # Log inference time per component

# Visualization
VISUALIZE_DETECTION = False      # Show YOLO detection results
VISUALIZE_SILHOUETTE = False     # Show background removal results
VISUALIZE_MESH = False           # Show 3D mesh after generation


# ============================================================================
# OPTIONAL COMPONENTS (set to False to skip)
# ============================================================================

# Pipeline steps
ENABLE_PREPROCESSING = True
ENABLE_INFERENCE = True
ENABLE_MESH_EXPORT = True      # Requires Blender
ENABLE_RIGGING = True           # Requires Blender + Rigify
ENABLE_FBX_EXPORT = True        # Requires Blender

# Additional processing
ENABLE_MESH_SIMPLIFICATION = False  # Reduce polygon count (requires trimesh)
ENABLE_TEXTURE_MAPPING = False      # UV map generation (experimental)
ENABLE_ANIMATION_EXPORT = False     # Export animation sequences


# ============================================================================
# ADVANCED CONFIGURATION
# ============================================================================

# Override default model directories for different operators
MODEL_PATHS = {
    'pixie': PIXIE_MODEL_DIR,
    'smplx': SMPLX_MODEL_DIR,
    'yolo': YOLO_MODEL_PATH,
}

# Custom SMPL-X model initialization kwargs
SMPLX_MODEL_KWARGS = {
    'batch_size': 1,
    'use_pca': False,
    'flat_hand_mean': True,
    'create_betas': True,
    'create_expression': True,
}

# Cache settings
CACHE_PIXIE_MODEL = True       # Keep model in memory after first use
CACHE_SMPLX_MODEL = True       # Keep SMPL-X model in memory
MAX_CACHE_SIZE_GB = 8          # Maximum total cache size

# Performance tuning
NUM_WORKERS = 4                # Parallel workers for data loading
PIN_MEMORY = True              # Pin memory for GPU transfers
DETERMINISTIC = False          # Set random seeds for reproducibility
RANDOM_SEED = 42               # Seed for reproducibility


# ============================================================================
# OUTPUT NAMING
# ============================================================================

# File naming patterns
NAMING_SCHEME = 'dated'        # 'dated' (with timestamp) or 'simple'
NAMING_DATE_FORMAT = '%Y%m%d_%H%M%S'  # Timestamp format if dated

# Intermediate outputs
OUTPUT_NAMES = {
    'cropped_image': '1_cropped_person.png',
    'silhouette': '2_silhouette.png',
    'rgba': '3_rgba.png',
    'params': 'params.json',
    'joints': 'params_joints.json',
    'obj': 'params.obj',
    'blend': 'params_rigged.blend',
    'fbx': 'params_rigged.fbx',
}


# ============================================================================
# CONFIGURATION CLASS (for programmatic access)
# ============================================================================

class Config:
    """Configuration object for easy access to settings."""
    
    def __init__(self):
        """Load configuration from module-level variables."""
        import sys
        module = sys.modules[__name__]
        
        for attr in dir(module):
            if not attr.startswith('_') and attr.isupper():
                setattr(self, attr.lower(), getattr(module, attr))
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        return {
            k: v for k, v in self.__dict__.items()
            if not callable(v)
        }
    
    def save(self, path: str):
        """Save configuration to JSON file."""
        import json
        with open(path, 'w') as f:
            json.dump(self.to_dict(), f, indent=4, default=str)
    
    @staticmethod
    def load(path: str):
        """Load configuration from JSON file."""
        import json
        cfg = Config()
        with open(path, 'r') as f:
            data = json.load(f)
        for k, v in data.items():
            setattr(cfg, k, v)
        return cfg


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

if __name__ == '__main__':
    # Load and display configuration
    cfg = Config()
    
    print("Current Configuration:")
    print("=" * 60)
    for key, value in sorted(cfg.__dict__.items()):
        print(f"  {key:30s} = {value}")
    
    # Save configuration for later use
    cfg.save('config_snapshot.json')
    print("\nConfiguration saved to config_snapshot.json")
    
    # Access specific settings
    print(f"\nDevice: {cfg.device}")
    print(f"Output Directory: {cfg.output_dir}")
    print(f"Use Rigify: {cfg.use_rigify}")
