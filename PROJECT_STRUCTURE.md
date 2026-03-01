# Project Structure & Architecture Analysis

## 🎯 Project Overview

**Single Image to Armature 3D Model** is a complete end-to-end pipeline that converts a single image of a person into a fully rigged, animated 3D human model with SMPL-X parameters.

**Flow:**  
Image → Image Processing → SMPL-X Prediction → 3D Mesh → Optional Blender Rigging → FBX Export

---

## 📁 Directory Structure

### Root Level Files
```
main.py                              Main entry point; orchestrates entire pipeline
requirements.txt                     Python dependencies (PyTorch, mediapipe, ultralytics, etc.)
config_template.py                   Configuration templates for model paths
PARAMETER_REFERENCE.py              Documentation of SMPL-X parameters (betas, poses, etc.)

SETUP_GUIDE.md                       Detailed installation instructions
QUICKSTART.md                        Quick reference for running the pipeline
START_HERE.md                        Getting started guide
README.md                            Full documentation
FINAL_SUMMARY.txt                    Summary of implementation
IMPLEMENTATION_SUMMARY.md            Implementation details
PIXIE_MANUAL_DOWNLOAD.txt           Manual download instructions for PIXIE model

check_requirements.py                Validates all model files and dependencies
verify_implementation.py             Verifies implementation integrity
test_*.py                            Various test scripts for debugging
download_*.py                        Scripts to download model weights
create_dummy_regressors.py          Creates dummy J14 regressor for testing
```

### 1. `core/` - Main Processing Modules

#### `core/preprocessing/process_silhouette.py`
**Purpose:** Image preprocessing pipeline
- **Quality Enhancement:** CLAHE (Contrast Limited Adaptive Histogram Equalization)
- **Object Detection:** YOLOv8 for finding person bounding box
- **Background Removal:** GrabCut algorithm + MediaPipe segmentation
- **Image Cropping:** Smart crop with margin adjustment

**Key Classes:**
- `PreprocessingPipeline` - Orchestrates all preprocessing steps

**Outputs:**
- `1_cropped_person.png` - Auto-cropped image to detected person
- `2_silhouette.png` - Binary silhouette mask
- `3_rgba.png` - RGBA with transparency mask

---

#### `core/inference/predict_smplx.py`
**Purpose:** SMPL-X parameter prediction using PIXIE model
- **Model:** PIXIE (from https://github.com/YadiraF/PIXIE)
- **Device:** GPU (CUDA) or CPU
- **Input:** 224×224 normalized image tensor
- **Output:** SMPL-X parameters in `params.json`

**Key Classes:**
- `SMPLXPredictor` - Loads PIXIE model and runs inference
- `validate_output_format()` - Validates predicted parameters

**Predicted Parameters (output):**
```json
{
  "betas": [10 shape parameters],
  "expression": [10 expression blendshapes],
  "body_pose": [63 values = 21 joints × 3 axis-angle],
  "global_orient": [3 values for global rotation],
  "jaw_pose": [3 values],
  "left_hand_pose": [45 values = 15 joints × 3],
  "right_hand_pose": [45 values = 15 joints × 3],
  "gender": "neutral|male|female"
}
```

**Key Fixes Made:**
1. Image resizing to PIXIE's hardcoded 224×224 requirement
2. J14 regressor extraction from SMPL-X model (shape: 14×10475)
3. Weight loading: Properly applying checkpoint weights with `.load_state_dict()`
4. Parameter extraction: Taking parameters from encoder output (body_code)
5. Image normalization to [0, 1] float32
6. Batch mode: body_only=True to skip problematic head/hand cropping

---

#### `core/rigged_model_generation/`
**Purpose:** 3D mesh generation and export

Files:
- `export_smplx_obj.py` - Export SMPL-X mesh to OBJ format
- `export_smplx_joints.py` - Export joint positions to JSON
- `rig_smplx_with_rigify.py` - Blender script to create armature
- `export_blend_to_unity_fbx.py` - Export rigged model to FBX

---

### 2. `PIXIE/` - PIXIE Model Library

**What it is:** PIXIE = Parametric Inference of eXpressive gaze and Expression
- Research model from https://github.com/YadiraF/PIXIE
- Predicts 3D human parameters from single image
- Uses HRNet encoder to extract image features
- Predicts body, head, and hand parameters separately

**Structure:**
```
PIXIE/
├── pixielib/
│   ├── pixie.py              # Main PIXIE class
│   ├── models/
│   │   ├── encoders.py       # HRNet, ResNet50 encoders
│   │   ├── SMPLX.py          # SMPL-X differentiable model
│   │   ├── FLAME.py          # FLAME face model
│   │   └── moderators.py     # Feature fusion modules
│   ├── utils/
│   │   ├── config.py         # Configuration (paths, model settings)
│   │   ├── util.py           # Utility functions
│   │   ├── tensor_cropper.py # Image cropping utils
│   │   └── rotation_converter.py # Rotation conversions
│   └── datasets/
│       └── keypoint_names.py # Joint naming conventions
│
├── data/
│   ├── pixie_model.tar       # Pretrained weights (737.8 MB)
│   ├── archive/              # Extracted tar contents
│   ├── SMPLX_NEUTRAL_2020.npz # SMPL-X model (159.5 MB)
│   └── smplx_extra_joints.yaml # Extra joint definitions
│
└── demos/
    ├── demo_fit_body.py      # Example body parameter fitting
    ├── demo_fit_face.py      # Example face parameter fitting
    └── demo_animate_body.py  # Example animation
```

**Key Dependencies:**
- SMPL-X model (10,475 vertices, 55 joints)
- FLAME face model (texture and shape)
- HRNet for image encoding

---

### 3. `data/` - Input/Output Data

```
data/
├── raw/
│   └── input.png            # Input image (user provides)
└── (output files go to outputs/)
```

---

### 4. `outputs/` - Generated Results

```
outputs/
├── 1_cropped_person.png     # Preprocessed image (224×224 for PIXIE)
├── 2_silhouette.png         # Extracted silhouette
├── 3_rgba.png               # RGBA with transparency
├── params.json              # ✅ SMPL-X parameters (THIS FILE YOU FIXED!)
├── params_joints.json       # Joint positions (if exported)
├── params.obj               # 3D mesh in OBJ (if exported)
├── params_rigged.blend      # Rigged Blender file (if --no-rig omitted)
└── params_rigged.fbx        # Unity FBX (if --no-fbx omitted)
```

---

### 5. `trials/` - Experimental Code

```
trials/
├── mesh_utils.py            # Mesh manipulation utilities
├── mesh_viewer.py           # 3D mesh visualization
├── mesh_anim.py             # Mesh animation examples
└── export_smplx_json_to_fbx.py # Alternative FBX export
```

---

### 6. `weights/` - Model Weights

```
weights/
└── yolov8n.pt              # YOLOv8 nano detector (for person detection)
```

---

## 🔄 Pipeline Flow

### Step 1: Image Preprocessing
```
Input Image (any size, any format)
    ↓
[Quality Enhancement]
    ├─ CLAHE (adaptive histogram equalization)
    └─ Gaussian blur
    ↓
[Person Detection]
    └─ YOLOv8n detector → bounding box
    ↓
[Image Cropping]
    └─ Crop to person with margin
    ↓
[Background Removal]
    ├─ MediaPipe segmentation or GrabCut
    └─ Extract silhouette
    ↓
Output: 1_cropped_person.png, 2_silhouette.png, 3_rgba.png
```

### Step 2: SMPL-X Prediction (PIXIE)
```
Input: 1_cropped_person.png (resized to 224×224)
    ↓
[Image Normalization]
    └─ Convert to [0,1] float32 tensor
    ↓
[Encoding]
    ├─ HRNet encoder extracts 2048-dim features
    ├─ Regressor networks predict parameters
    └─ body_code = {shape, pose, expression, etc.}
    ↓
[Decoding]
    ├─ Convert parameters to 3D mesh
    └─ Generate 10,475 vertices
    ↓
[Parameter Extraction]
    └─ Save body_code parameters to params.json
    ↓
Output: params.json with SMPL-X parameters
```

### Step 3: 3D Mesh Generation (Optional)
```
SMPL-X Parameters + Model
    ↓
[SMPL-X Forward Pass]
    └─ Generate 3D vertices, joints, faces
    ↓
[Export]
    ├─ OBJ format (params.obj)
    └─ Vertex colors + texture mapping
```

### Step 4: Blender Rigging (Optional, requires Blender)
```
params.obj + params.json
    ↓
[Blender Script]
    ├─ Import OBJ mesh
    ├─ Add Rigify armature
    └─ Auto-weight vertices to bones
    ↓
[Export]
    ├─ Rigged .blend (params_rigged.blend)
    └─ FBX for game engines (params_rigged.fbx)
```

---

## 📊 Key Parameters

### SMPL-X Model Format
```
SMPL-X has 127 total parameters per frame:

1. betas (10)           - Shape parameters (thin/fat, tall/short, etc.)
2. global_orient (3)    - Global rotation (axis-angle)
3. body_pose (63)       - 21 joints × 3 (axis-angle rotations)
4. left_hand_pose (45)  - 15 joints × 3
5. right_hand_pose (45) - 15 joints × 3
6. jaw_pose (3)         - Jaw rotation
7. expression (10)      - Facial blendshapes
8. left_eye_pose (6)    - Eye rotation (optional)
9. right_eye_pose (6)   - Eye rotation (optional)

Total: 127 parameters per frame (without eyes)
```

### Body Joints (21 total)
```
0: Pelvis
1-3: Left leg (hip, knee, ankle)
4-6: Right leg (hip, knee, ankle)
7-9: Spine (3 levels)
10: Neck
11: Head
12-14: Left arm (shoulder, elbow, wrist)
15-20: Left hand (5 fingers + 1 extra)
21-23: Right arm (shoulder, elbow, wrist)
24-29: Right hand (5 fingers + 1 extra)
```

---

## 🔧 Dependencies & Requirements

### Core Libraries
```
torch==2.5.1+cu118      # PyTorch with CUDA
numpy==1.23.5           # (constrained by SMPL-X compatibility)
opencv-python           # Image processing
Pillow                  # Image I/O
scikit-image            # Image algorithms
```

### Detection & Segmentation
```
ultralytics             # YOLOv8 for person detection
mediapipe==0.10.14      # Pose/hand detection & segmentation
```

### 3D Models
```
smplx                   # SMPL-X body model
chumpy                  # Numerical backend for SMPL-X
```

### Optional (for Blender export)
```
bpy                     # Blender Python API (requires Blender 3.5+)
```

---

## ✅ Current Status

### Working ✅
- [x] Image preprocessing (cropping, silhouette, RGBA)
- [x] PIXIE model loading with proper weight application
- [x] SMPL-X parameter prediction
- [x] Parameter extraction (betas, poses, expression)
- [x] JSON export

### Fixed Issues 🔧
1. **Image Size**: Resized all images to PIXIE's hardcoded 224×224
2. **J14 Regressor**: Extracted correct shape (14×10475) from SMPL-X model
3. **Weight Loading**: Added `.load_state_dict()` to actually apply weights to models
4. **Parameter Extraction**: Changed from predictions dict to body_code dict
5. **Body-only Mode**: Enabled to skip problematic head/hand cropping

### Not Yet Implemented
- [ ] OBJ mesh export (file path issue - needs investigating)
- [ ] Blender rigging (optional, requires Blender installation)
- [ ] FBX export (depends on Blender)

---

## 🚀 How to Use

### 1. Run Full Pipeline (Parameters + Preprocessing)
```bash
python main.py data/raw/input.png --no-rig --no-fbx
```

### 2. Check Parameters
```bash
cat outputs/params.json
```

### 3. Validate Betas (Shape Parameters)
```python
import json
p = json.load(open('outputs/params.json'))
print("Betas (shape):", p['betas'])
print("Body pose:", p['body_pose'][:10], "...")
print("Gender:", p['gender'])
```

---

## 📝 Notes

- All predictions are in **numpy/tensor format** → converted to Python lists for JSON
- Angles are in **axis-angle representation** (not Euler or quaternion)
- Body pose parameters are **relative rotations** (not absolute)
- Images are **normalized to [0, 1] range** before PIXIE inference
- PIXIE works best with **centered, well-lit images** of full bodies
- Gender detection is **automatic** (based on predicted shape parameters)

---

## 🔍 Troubleshooting

**Issue:** All parameters are 0.0  
**Fix:** Ensure PIXIE weights are loaded with `.load_state_dict()` ✅

**Issue:** Image size mismatch  
**Fix:** Resize all inputs to 224×224 ✅

**Issue:** Regressor shape error  
**Fix:** Extract J14 from full J_regressor (14×10475) ✅

**Issue:** CUDA out of memory  
**Fix:** Use `--device cpu` or reduce batch size

---
