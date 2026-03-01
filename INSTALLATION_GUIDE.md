# Installation & Setup Guide

Complete step-by-step guide to get the **Single Image to Armature 3D Model** project running on your machine.

**Estimated Time:** 20-30 minutes (excluding model downloads)  
**Disk Space Required:** ~4 GB (models + dependencies)  
**GPU Recommended:** NVIDIA with CUDA 11.8+ for GPU acceleration

---

## 📋 Prerequisites

### System Requirements
- **Python:** 3.8 or higher (tested with 3.10)
- **OS:** Windows, macOS, or Linux
- **GPU:** NVIDIA GPU with CUDA support (optional but recommended)
- **RAM:** 8 GB minimum (16 GB recommended)
- **Disk Space:** 4-5 GB for models and dependencies

### Check Your Setup
```bash
python --version           # Should be 3.8+
nvidia-smi                 # GPU check (Windows/Linux only)
```

---

## 🚀 Step 1: Clone & Environment Setup

### 1.1 Clone Repository
```bash
git clone <your-repo-url> single_image_to_armature_3D_model
cd single_image_to_armature_3D_model
```

### 1.2 Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 1.3 Upgrade pip
```bash
pip install --upgrade pip setuptools wheel
```

---

## 🔧 Step 2: Install Dependencies

### 2.1 Install PyTorch (GPU + CUDA 11.8)
```bash
# GPU (CUDA 11.8) - Recommended
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# CPU Only (if no GPU)
pip install torch torchvision torchaudio
```

**Verify Installation:**
```bash
python -c "import torch; print(f'PyTorch {torch.__version__}'); print(f'CUDA: {torch.cuda.is_available()}')"
```

### 2.2 Install Project Dependencies
```bash
pip install -r requirements.txt
```

**What's installed:**
- numpy (1.23.5) - constrained for SMPL-X compatibility
- opencv-python - image processing
- mediapipe (0.10.14) - pose/hand detection
- ultralytics - YOLOv8 for person detection
- scikit-image, Pillow - image utilities
- smplx - SMPL-X body model
- chumpy - numerical backend
- pyyaml, requests, absl-py - misc utilities

### 2.3 Install PIXIE from Source
```bash
# Clone PIXIE repository
git clone https://github.com/YadiraF/PIXIE.git

# Install PIXIE locally
cd PIXIE
pip install -e .
cd ..
```

**Verify PIXIE Installation:**
```bash
python -c "from pixielib.pixie import PIXIE; print('✓ PIXIE imported successfully')"
```

---

## 📥 Step 3: Download Model Weights

### 3.1 SMPL-X Model (159.5 MB) - **REQUIRED**

**IMPORTANT:** SMPL-X requires registration

1. Go to: https://smpl-x.is.tue.mpg.de/
2. Register for free account
3. Download: `SMPL_X_NEUTRAL.npz` (or `SMPLX_NEUTRAL_2020.npz`)
4. Place in project:
   ```
   PIXIE/data/SMPLX_NEUTRAL_2020.npz
   ```

### 3.2 PIXIE Model Weights (737.8 MB) - **REQUIRED**

**Option A: Automatic Download**
```bash
python download_pixie_model_improved.py
```

**Option B: Manual Download**
1. Download from: https://download.is.tue.mpg.de/projects/pixie/downloads/pixie_model.tar
2. Extract to: `PIXIE/data/pixie_model.tar`
3. Extract tar file:
   ```bash
   cd PIXIE/data
   tar -xf pixie_model.tar
   cd ../..
   ```

### 3.3 YOLOv8 Model (64 MB) - Auto-downloaded
```bash
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

This will automatically download and cache the model.

### 3.4 Verify All Models
```bash
python check_requirements.py
```

**Expected Output:**
```
✓ SMPL-X Model                      159.5 MB
✓ PIXIE Model Weights               737.8 MB
✓ Extra Joints Config                 0.0 MB
✓ All requirements met! Pipeline is ready to use.
```

---

## 🎯 Step 4: Test Installation

### 4.1 Run Verification Test
```bash
python verify_implementation.py
```

### 4.2 Quick Inference Test
```bash
# Test with provided sample image
python main.py PIXIE/TestSamples/body/person.jpg --no-rig --no-fbx
```

**Expected Output:**
```
[STEP 1] Image Preprocessing
  ✓ Cropped image: outputs\1_cropped_person.png
  ✓ Silhouette: outputs\2_silhouette.png
  ✓ RGBA: outputs\3_rgba.png

[STEP 2] SMPL-X Parameter Prediction
  ✓ Prediction complete. Shape (betas): 10
  ✓ Parameters saved: outputs\params.json

[STEP 3] SMPL-X Mesh Export
  → Exporting...

PIPELINE COMPLETE ✓
```

### 4.3 Check Output Parameters
```bash
python -c "import json; p=json.load(open('outputs/params.json')); print('Betas:', p['betas'][:3]); print('Body pose length:', len(p['body_pose']))"
```

---

## 📷 Step 5: Run Full Pipeline

### 5.1 Basic Usage (Parameters Only)
```bash
# Create test image directory
mkdir -p data/raw
# Copy your image as: data/raw/input.png

# Run pipeline
python main.py data/raw/input.png --no-rig --no-fbx
```

### 5.2 Full Pipeline (with Blender)
**Requires Blender 3.5+ installation**

```bash
python main.py data/raw/input.png
```

This will also generate:
- `outputs/params.obj` - 3D mesh
- `outputs/params_rigged.blend` - Rigged Blender file
- `outputs/params_rigged.fbx` - Unity-compatible FBX

### 5.3 Command-Line Options
```bash
python main.py <image_path> [options]

Options:
  --output-dir DIR        Output directory (default: outputs)
  --device {cuda,cpu}     Device to use (auto-detected)
  --gender {m,f,n}        Override gender (m=male, f=female, n=neutral)
  --no-rig                Skip Blender rigging (faster)
  --no-fbx                Skip FBX export
```

---

## 🔍 Troubleshooting

### Import Errors

**Error:** `ModuleNotFoundError: No module named 'pixielib'`
```bash
# Solution: PIXIE is not installed
cd PIXIE
pip install -e .
cd ..
```

**Error:** `ModuleNotFoundError: No module named 'smplx'`
```bash
pip install smplx
```

### Model Not Found

**Error:** `FileNotFoundError: SMPLX_NEUTRAL_2020.npz not found`
```bash
# Solution: Download from https://smpl-x.is.tue.mpg.de/
# Place in: PIXIE/data/SMPLX_NEUTRAL_2020.npz
```

**Error:** `FileNotFoundError: pixie_model.tar not found`
```bash
# Solution: Run automatic download
python download_pixie_model_improved.py
```

### CUDA Errors

**Error:** `RuntimeError: CUDA out of memory`
```bash
# Solution 1: Use CPU instead
python main.py image.png --device cpu

# Solution 2: Clear cache
import torch
torch.cuda.empty_cache()
```

**Error:** `CUDA version mismatch`
```bash
# Reinstall PyTorch for correct CUDA version
pip uninstall torch torchvision torchaudio
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Image Processing Errors

**Error:** `All parameters are 0.0`
```bash
# This is FIXED in the current version
# If still occurring, verify weights are loaded:
python verify_implementation.py
```

**Error:** `Image size mismatch`
```bash
# Images are automatically resized to 224×224
# Should not occur in current version
```

### Numpy Version Conflict

**Error:** `The current version of numpy is too new`
```bash
# Solution: Reinstall with constrained version
pip install numpy==1.23.5
```

---

## 📊 Expected Output Structure

After successful pipeline run, you'll have:

```
outputs/
├── 1_cropped_person.png        # Preprocessed image (320×320)
├── 2_silhouette.png            # Silhouette mask
├── 3_rgba.png                  # RGBA output
├── params.json                 # SMPL-X parameters ✅
├── params_joints.json          # Joint positions (optional)
├── params.obj                  # 3D mesh (optional)
├── params_rigged.blend         # Blender file (optional)
└── params_rigged.fbx           # FBX for Unity (optional)
```

**Sample params.json:**
```json
{
  "betas": [0.0167, -0.1246, 0.0812, ...],
  "expression": [0.0, 0.0, ...],
  "body_pose": [0.881, -0.451, -0.144, ...],
  "global_orient": [0.997, -0.077, 0.016],
  "jaw_pose": [0.0, 0.0, 0.0],
  "left_hand_pose": [...45 values...],
  "right_hand_pose": [...45 values...],
  "gender": "neutral"
}
```

---

## 🎓 Understanding the Output

### SMPL-X Parameters (params.json)

| Parameter | Size | Description |
|-----------|------|-------------|
| **betas** | 10 | Shape parameters (0=thin, positive=fat; etc.) |
| **global_orient** | 3 | Global rotation (axis-angle representation) |
| **body_pose** | 63 | 21 joints × 3 (body pose rotations) |
| **jaw_pose** | 3 | Jaw rotation |
| **expression** | 10 | Facial blendshapes |
| **left_hand_pose** | 45 | Left hand (15 joints × 3) |
| **right_hand_pose** | 45 | Right hand (15 joints × 3) |

**Total:** 127+ parameters per frame

### Using Parameters Elsewhere

**Render 3D Model:**
```python
import smplx
import torch

# Load parameters
params = json.load(open('outputs/params.json'))

# Create SMPL-X model
model = smplx.create(
    model_path='PIXIE/data',
    model_type='smplx',
    gender=params['gender'],
    batch_size=1,
    num_betas=10
)

# Generate vertices
betas = torch.tensor([params['betas']], dtype=torch.float32)
body_pose = torch.tensor([params['body_pose']], dtype=torch.float32)
global_orient = torch.tensor([params['global_orient']], dtype=torch.float32)
# ... etc

output = model(
    betas=betas,
    body_pose=body_pose,
    global_pose=global_orient,
    # ... other parameters
)
vertices = output.vertices  # (1, 10475, 3)
```

---

## 💻 System Specifications

### Minimum Requirements
- Python 3.8
- 8 GB RAM
- 5 GB disk space
- CPU-only processing (slow)

### Recommended Setup
- Python 3.10+
- 16 GB RAM
- NVIDIA GPU (RTX 2060+)
- SSD with 5-10 GB space
- Ubuntu 20.04 or Windows 10+

### Performance Estimates

| Configuration | Time Per Image |
|---------------|----------------|
| CPU (Intel i7) | 60-120 seconds |
| GPU (RTX 2060) | 5-10 seconds |
| GPU (RTX 3090) | 1-2 seconds |

---

## ❓ FAQ

**Q: Do I need NVIDIA GPU?**  
A: No, but it's 10-50x faster. CPU inference still works but takes 1-2 minutes per image.

**Q: Can I use AMD GPU?**  
A: AMD ROCm support is possible but not currently tested. You'd need PyTorch with ROCm.

**Q: Do I need Blender?**  
A: Only if you want to rig and export FBX. Parameters work without it using `--no-rig`.

**Q: What image formats work?**  
A: PNG, JPG, JPEG, BMP. Any standard image format that OpenCV supports.

**Q: How accurate are the predictions?**  
A: PIXIE is trained on diverse datasets. Accuracy varies based on:
- Image resolution (higher is better)
- Lighting conditions (even lighting is better)
- Pose variation (common poses have better accuracy)
- Occlusion (occluded bodies have lower accuracy)

**Q: Can I process multiple images?**  
A: Currently processes one at a time. Batch processing possible with code modifications.

**Q: How do I use the output FBX in Unity?**  
A: Import into Unity and configure the Humanoid animator. The FBX is pre-rigged for standard humanoid setup.

---

## 📈 Next Steps

1. ✅ Complete installation (you are here)
2. 📷 Place your image in `data/raw/`
3. 🚀 Run: `python main.py data/raw/input.png --no-rig --no-fbx`
4. 📊 Check: `outputs/params.json`
5. 🎮 Use parameters in your application

---

## 📞 Support

If you encounter issues:

1. **Check the logs** - Error messages are descriptive
2. **Run verification**: `python verify_implementation.py`
3. **Check requirements**: `python check_requirements.py`
4. **See PROJECT_STRUCTURE.md** for architecture details

---

## 📝 License & Attribution

- **PIXIE**: Original paper and model by YadiraF et al.
- **SMPL-X**: Model by Max Planck Institute
- **YOLOv8**: Ultralytics
- **MediaPipe**: Google

See LICENSE file for details.

---

**Ready to get started? Go to Step 1!** 🚀
