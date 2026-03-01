# ⚡ Quick Start Guide

**Get up and running in 5 minutes!**

---

## 1️⃣ Install Dependencies (First Time Only)

```bash
# Create environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install PyTorch (GPU recommended)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Install everything else
pip install -r requirements.txt

# Install PIXIE (required)
git clone https://github.com/YadiraF/PIXIE.git
cd PIXIE && pip install -e . && cd ..
```

## 2️⃣ Download Models

### SMPL-X Models
1. Register: https://smpl-x.is.tue.mpg.de/
2. Download "SMPL-X-1.1" zip
3. Extract to `models/` folder
   ```
   models/
   ├── smplx/
   │   ├── SMPLX_NEUTRAL.npz
   │   ├── SMPLX_MALE.npz
   │   └── SMPLX_FEMALE.npz
   └── ...
   ```

### PIXIE Models
- Automatically downloaded on first use (~500MB)
- Or manually from: [Google Drive](https://drive.google.com/file/d/1L0nzvNiUfZlKSTJ_KU7nF-2cZzJJJV-h/view?usp=sharing)

### YOLO Weights
```bash
mkdir -p weights
# File: weights/yolov8n.pt (auto-downloads on first use)
```

## 3️⃣ Run Pipeline

```bash
# Basic usage
python main.py data/raw/person.jpg

# Specify output directory
python main.py data/raw/person.jpg --output-dir my_outputs

# Inference only (skip Blender)
python main.py data/raw/person.jpg --no-rig --no-fbx

# Force CPU (no GPU needed)
python main.py data/raw/person.jpg --device cpu
```

## 4️⃣ Check Results

```bash
ls outputs/
# 1_cropped_person.png    ← Detected person
# 2_silhouette.png        ← Background removed
# 3_rgba.png              ← RGBA image
# params.json             ← SMPL-X parameters ✓
# params_joints.json      ← Joint positions
# params.obj              ← 3D mesh
# params_rigged.blend     ← Rigged in Blender
# params_rigged.fbx       ← Final FBX for game engines
```

---

## 📊 Output Format

`outputs/params.json`:
```json
{
    "betas": [shape_param_1, ..., shape_param_10],
    "expression": [expr_1, ..., expr_10],
    "jaw_pose": [x, y, z],
    "body_pose": [j1_x, j1_y, j1_z, j2_x, ..., j21_z],
    "left_hand_pose": [15 joint angles],
    "right_hand_pose": [15 joint angles],
    "global_orient": [x, y, z],
    "transl": [x, y, z],
    "gender": "neutral"
}
```

---

## 🐛 Common Issues

| Problem | Solution |
|---------|----------|
| "PIXIE not found" | `git clone https://github.com/YadiraF/PIXIE.git && cd PIXIE && pip install -e .` |
| "CUDA out of memory" | `python main.py image.jpg --device cpu` |
| "No person detected" | Make sure image clearly shows a person |
| "Blender not found" | Install from https://www.blender.org/download/ |

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed troubleshooting.

---

## 🎯 Next Steps

- **Use Python API**: See [PARAMETER_REFERENCE.py](PARAMETER_REFERENCE.py)
- **Full documentation**: [README.md](README.md)
- **Configuration**: Copy and edit [config_template.py](config_template.py)
- **Implementation details**: [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)

---

## ✅ Verification

Test your setup:
```bash
python -c "
import torch
from core.preprocessing.process_silhouette import PreprocessingPipeline
from core.inference import SMPLXPredictor
print('✓ All modules loaded')
print(f'✓ GPU available: {torch.cuda.is_available()}')
"
```

---

**That's it! You're ready to convert images to 3D avatars.** 🚀

For more details, see [README.md](README.md) or [SETUP_GUIDE.md](SETUP_GUIDE.md).
