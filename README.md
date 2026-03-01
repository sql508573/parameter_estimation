# Single Image to Armature 3D Model

**Convert a single photo into a fully rigged 3D human avatar with SMPL-X parameters in seconds.**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/pytorch-2.5+-red.svg)](https://pytorch.org/)
[![CUDA 11.8](https://img.shields.io/badge/CUDA-11.8-green.svg)](https://developer.nvidia.com/cuda-toolkit)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 What It Does

**Input:** A photo of a person  
**Output:** Complete 3D human model with:
- ✅ 10 shape parameters (betas)
- ✅ 63 pose parameters (21 joints)
- ✅ 10 facial expressions
- ✅ Hand pose & gesture parameters
- ✅ Rigged 3D mesh (optional)
- ✅ Game-ready FBX file (optional)

**Pipeline:** Photo → Preprocessing → SMPL-X Prediction → 3D Mesh → Blender Rig → FBX

---

## 🚀 Quick Start (2 minutes)

### 1️⃣ Installation
```bash
git clone <your-repo-url>
cd single_image_to_armature_3D_model
python -m venv venv
venv\Scripts\activate  # or: source venv/bin/activate (macOS/Linux)

pip install --upgrade pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install -r requirements.txt

git clone https://github.com/YadiraF/PIXIE.git
cd PIXIE && pip install -e . && cd ..
```

### 2️⃣ Download Models (5-10 mins)
See [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md#step-3-download-model-weights) for detailed model downloads.

**Required Files:**
- SMPL-X model (159.5 MB): https://smpl-x.is.tue.mpg.de/ (register first)
- PIXIE weights (737.8 MB): Auto-download or manual
- YOLOv8 (64 MB): Auto-downloaded

### 3️⃣ Run Pipeline
```bash
# Parameters only (fastest)
python main.py data/raw/photo.jpg --no-rig --no-fbx

# Full pipeline with Blender rigging (requires Blender 3.5+)
python main.py data/raw/photo.jpg
```

### ✅ Check Output
```bash
cat outputs/params.json
```

---

## 📖 Full Documentation

| Guide | Purpose |
|-------|---------|
| **[INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)** | ⭐ **START HERE** - Complete setup instructions |
| **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** | Architecture & folder overview |
| **[PARAMETER_REFERENCE.py](PARAMETER_REFERENCE.py)** | SMPL-X parameter documentation |

---

## 💻 System Requirements

### Minimum
- Python 3.8+
- 8 GB RAM
- 5 GB disk space
- Runs on CPU (slow)

### Recommended
- Python 3.10+
- NVIDIA GPU (RTX 2060+)
- 16 GB RAM
- SSD storage

### Performance
| Device | Speed |
|--------|-------|
| CPU (i7) | 60-120 sec/image |
| GPU (RTX 2060) | 5-10 sec/image |
| GPU (RTX 3090) | 1-2 sec/image |

---

## 📷 Usage Examples

### Basic Inference (Parameters Only)
```bash
python main.py data/raw/person.jpg --no-rig --no-fbx
```

### Full Pipeline with Blender
```bash
python main.py data/raw/person.jpg
```

### Specify Output Directory
```bash
python main.py data/raw/person.jpg --output-dir my_outputs --no-rig --no-fbx
```

### Use CPU Instead of GPU
```bash
python main.py data/raw/person.jpg --device cpu --no-rig --no-fbx
```

### View Generated Parameters
```python
import json
params = json.load(open('outputs/params.json'))
print("Shape:", params['betas'][:5])
print("Pose:", params['body_pose'][:10])
print("Gender:", params['gender'])
```

### Output Files

```
outputs/
├── 1_cropped_person.png          # Auto-cropped to detected person
├── 2_silhouette.png              # Extracted silhouette mask
├── 3_rgba.png                    # RGBA image with transparency
├── params.json                   # Predicted SMPL-X parameters
├── params_joints.json            # Joint positions (from Blender)
├── params.obj                    # 3D mesh in OBJ format
├── params_rigged.blend           # Rigged mesh (Blender file)
└── params_rigged.fbx             # Unity-compatible FBX
```

---

## 📋 Features

### Image Processing
- ✅ Automatic quality enhancement (CLAHE, Gaussian blur)
- ✅ Person detection (YOLOv8n)
- ✅ Background removal (GrabCut)
- ✅ Smart cropping with margin adjustment

### SMPL-X Prediction
- ✅ **PIXIE** for single-image 3D human prediction
- ✅ Body shape parameters (betas: 10 floats)
- ✅ Pose as axis-angle rotations
  - Global orientation (3)
  - Body pose (21 joints × 3 = 63)
  - Left hand pose (15 joints × 3 = 45)
  - Right hand pose (15 joints × 3 = 45)
- ✅ Facial expression (10 blendshape parameters)
- ✅ Jaw rotation (3)
- ✅ Automatic gender detection (male/female/neutral)

### 3D Rigging & Export
- ✅ **Blender + Rigify** for automatic armature generation
- ✅ Mesh island separation (head, hands, body, etc.)
- ✅ Per-piece vertex weighting
- ✅ Bone reparenting for Unity Humanoid compatibility
- ✅ FBX export with deform bones only (no control bones)

### Device Support
- ✅ CUDA GPU acceleration (5-10x faster)
- ✅ CPU fallback for laptops/servers
- ✅ Auto-detection of available hardware

---

## 🏗️ Pipeline Architecture

```
Image (PNG/JPG)
    ↓
[1] PREPROCESSING
    • Quality enhancement
    • Object detection (YOLO)
    • Person cropping
    • Background removal (GrabCut)
    ↓
Processed Image (RGBA)
    ↓
[2] SMPL-X PREDICTION (PIXIE)
    • Load pretrained PIXIE model
    • Extract: betas, pose, expression, gender
    ↓
SMPL-X Parameters (JSON)
    ↓
[3] MESH EXPORT (Blender)
    • Generate OBJ mesh from params
    • Extract joint positions
    ↓
OBJ Mesh + Joints JSON
    ↓
[4] RIGGING (Rigify)
    • Create metarig
    • Position all bones
    • Separate mesh islands
    • Automatic weight painting
    • Rename for Unity compatibility
    ↓
Rigged Blender File
    ↓
[5] FBX EXPORT
    • Export for game engines (Unity)
    • Strip control bones
    • Set correct axes
    ↓
Final FBX Model
```

---

## 💻 Module Overview

### Core Modules

```
core/
├── preprocessing/
│   ├── process_silhouette.py      # Image preprocessing pipeline
│   └── resize_silhouettepy        # Mask resizing utility
│
├── inference/
│   ├── __init__.py
│   └── predict_smplx.py           # PIXIE inference wrapper
│
└── rigged_model_generation/
    ├── export_smplx_obj.py        # OBJ + parameters export
    ├── export_smplx_joints.py      # Joint extraction
    ├── rig_smplx_with_rigify.py    # Armature generation
    └── export_blend_to_unity_fbx.py # FBX export
```

### Main Entry Point

```python
# main.py - Orchestrates entire pipeline
from core.preprocessing.process_silhouette import PreprocessingPipeline
from core.inference.predict_smplx import SMPLXPredictor

pipeline = SingleImageTo3DPipeline(output_dir='outputs/', gender='neutral')
results = pipeline.run_full_pipeline('image.jpg', skip_rigging=False)
# Returns: {
#     'cropped_image': str,
#     'silhouette': str,
#     'params_json': str,
#     'obj': str,
#     'joints_json': str,
#     'rigged_blend': str,
#     'fbx': str
# }
```

---

## 🎯 Advanced Usage

### Python API

```python
from core.inference import SMPLXPredictor
from core.preprocessing.process_silhouette import PreprocessingPipeline
import json

# 1. Preprocess image
preproc = PreprocessingPipeline(yolo_model='weights/yolov8n.pt')
img = cv2.imread('image.jpg')
enhanced = preproc.quality_enhancement(img)
bbox = preproc.object_detection(enhanced)
cropped = preproc.image_cropper(enhanced, bbox)
rgba, silhouette = preproc.background_removal(cropped)
cv2.imwrite('silhouette.png', silhouette * 255)

# 2. Predict SMPL-X parameters
predictor = SMPLXPredictor(model_dir='pixie_models/', device='cuda')
params = predictor.predict('image.jpg')

# 3. Save parameters
with open('params.json', 'w') as f:
    json.dump(params, f, indent=4)

print(params.keys())
# dict_keys(['betas', 'expression', 'jaw_pose', 'body_pose', 
#            'global_orient', 'right_hand_pose', 'left_hand_pose', 
#            'transl', 'gender'])
```

### Batch Processing

```python
from pathlib import Path
from core.inference import SMPLXPredictor

predictor = SMPLXPredictor()  # Load once, reuse

for image_path in Path('data/raw/').glob('*.jpg'):
    result = predictor.predict_and_save(
        str(image_path),
        output_path=f'outputs/{image_path.stem}.json'
    )
    print(f"✓ {image_path.name}")
```

### Custom Configuration

```python
from core.inference import SMPLXPredictor

# Use CPU instead of GPU
predictor = SMPLXPredictor(device='cpu')

# Override model directory
predictor = SMPLXPredictor(model_dir='/path/to/pixie/models/')

# Disable face-related parameters
predictor = SMPLXPredictor(use_face=False)
```

---

## 📊 Parameter Format

### Output JSON Structure

```json
{
    "betas": [
        0.123, -0.456, 0.789, -0.234, 0.567,
        -0.890, 0.123, -0.456, 0.789, -0.234
    ],
    "expression": [
        0.1, 0.2, 0.15, 0.0, 0.05,
        -0.1, 0.08, -0.02, 0.12, 0.03
    ],
    "jaw_pose": [0.05, 0.02, -0.03],
    "body_pose": [
        0.1, 0.2, 0.15, -0.1, 0.05, 0.08,
        ...60 more floats...
    ],
    "global_orient": [0.0, 0.0, 0.0],
    "left_hand_pose": [
        0.02, 0.01, -0.01, ...42 more floats...
    ],
    "right_hand_pose": [
        -0.02, 0.01, 0.01, ...42 more floats...
    ],
    "transl": [0.0, 0.0, 0.0],
    "gender": "neutral"
}
```

### Parameter Descriptions

| Parameter | Shape | Description |
|-----------|-------|-------------|
| `betas` | (10,) | Body shape parameters (PCA coefficients) |
| `body_pose` | (63,) | Body joint rotations (21 joints × 3 axis-angle) |
| `left_hand_pose` | (45,) | Left hand joint rotations (15 joints × 3) |
| `right_hand_pose` | (45,) | Right hand joint rotations (15 joints × 3) |
| `expression` | (10,) | Facial expression parameters |
| `jaw_pose` | (3,) | Jaw rotation (axis-angle) |
| `global_orient` | (3,) | Global body rotation (axis-angle) |
| `transl` | (3,) | Translation (x, y, z) |

---

## ⚙️ Requirements

### Minimum

- Python 3.8+
- PyTorch 1.13+
- 8GB RAM
- CUDA 11.0+ (optional, CPU supported)

### Recommended

- Python 3.10+
- PyTorch 2.0+
- 16GB+ RAM
- CUDA 11.8+ with 8GB+ VRAM
- Blender 3.5+ LTS (for rigging/FBX)

---

## 📦 Dependencies

See `requirements.txt` for full list. Key packages:

- **PIXIE**: 3D face and body prediction from image
- **SMPL-X**: Parametric body model
- **PyTorch**: Deep learning framework
- **OpenCV**: Image processing
- **Mediapipe**: Face segmentation
- **Ultralytics YOLO**: Person detection
- **Blender Python API**: Rigging and export (optional)

---

## 🐛 Troubleshooting

### Common Issues

**Q: "PIXIE not found"**
```bash
git clone https://github.com/YadiraF/PIXIE.git
cd PIXIE && pip install -e . && cd ..
```

**Q: "CUDA out of memory"**
```bash
python main.py image.jpg --device cpu
```

**Q: "No person detected"**
- Ensure image shows clear frontal/3/4 view
- Try a higher quality image (512×512px minimum)
- Manually crop if auto-detection fails

**Q: "Blender not found"**
- Install Blender 3.5+: https://www.blender.org/download/
- Add to PATH or use full path: `/path/to/blender --background ...`

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed troubleshooting.

---

## 📄 Configuration Files

### `main.py` CLI Arguments

```bash
python main.py <image_path> [OPTIONS]

Options:
  --output-dir DIR      Output directory (default: outputs)
  --gender {male,female,neutral}  Override SMPL-X gender (default: auto)
  --no-rig              Skip Blender rigging step
  --no-fbx              Skip FBX export step
  --device {cuda,cpu}   Force device (default: auto-detect)

Examples:
  python main.py person.jpg
  python main.py person.jpg --gender female --output-dir my_outputs
  python main.py person.jpg --no-rig  # Inference only
```

---

## 🎓 Citation

If you use this pipeline, please cite the original papers:

```bibtex
@inproceedings{PIXIE,
  title={Learning an Animatable Detailed 3D Face Model from In-The-Wild Images},
  author={Feng, Yao and Feng, Haiwen and Black, Michael J and Bolkart, Timo},
  journal={ACM Transactions on Graphics (TOG)},
  year={2021}
}

@inproceedings{SMPLX,
  title={Expressive Body Capture: 3D Hands, Face, and Body From a Single Image},
  author={Pavlakos, Georgios and Choutas, Vasileios and Ghorbani, Nima and others},
  journal={IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  year={2019}
}
```

---

## 📝 License

MIT License - see LICENSE file for details

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📧 Support

- **Issues**: GitHub Issues page
- **Discussions**: GitHub Discussions
- **Documentation**: See docs/ folder

---

## 🔗 Related Projects

- **PIXIE**: https://github.com/YadiraF/PIXIE
- **SMPL-X**: https://smpl-x.is.tue.mpg.de/
- **SMPL**: https://smpl.is.tue.mpg.de/
- **Rigify**: https://docs.blender.org/manual/latest/addons/rigging/rigify/

---

**Last Updated**: March 2026  
**Status**: Production Ready ✓
