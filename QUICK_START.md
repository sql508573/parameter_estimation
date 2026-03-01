# Quick Reference Card

## ⚡ TL;DR - 5 Minute Setup

```bash
# 1. Clone & setup
git clone <repo> && cd single_image_to_armature_3D_model
python -m venv venv && venv\Scripts\activate

# 2. Install
pip install --upgrade pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install -r requirements.txt
git clone https://github.com/YadiraF/PIXIE.git && cd PIXIE && pip install -e . && cd ..

# 3. Download models
# Download SMPL-X from: https://smpl-x.is.tue.mpg.de/ → PIXIE/data/SMPLX_NEUTRAL_2020.npz
# Auto-download PIXIE: python download_pixie_model_improved.py
# Verify: python check_requirements.py

# 4. Run
python main.py data/raw/photo.jpg --no-rig --no-fbx
```

---

## 📋 Checklist Before Running

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] PyTorch installed (with CUDA if using GPU)
- [ ] `pip install -r requirements.txt`
- [ ] PIXIE cloned: `git clone https://github.com/YadiraF/PIXIE.git`
- [ ] PIXIE installed: `cd PIXIE && pip install -e . && cd ..`
- [ ] SMPL-X model downloaded (159.5 MB)
- [ ] PIXIE weights downloaded (737.8 MB)
- [ ] YOLOv8 weights available (auto-download on first run)
- [ ] `python check_requirements.py` passes ✅

---

## 🎯 Most Common Commands

```bash
# Test installation
python verify_implementation.py

# Check all models present
python check_requirements.py

# Run inference (parameters only - fastest)
python main.py data/raw/person.jpg --no-rig --no-fbx

# Run full pipeline (requires Blender)
python main.py data/raw/person.jpg

# Use CPU instead of GPU
python main.py data/raw/person.jpg --device cpu --no-rig --no-fbx

# View output parameters
python -c "import json; print(json.dumps(json.load(open('outputs/params.json')), indent=2))"
```

---

## 📥 Model Downloads

### Must-Have (Required)

| Model | Size | Download |
|-------|------|----------|
| SMPL-X | 159.5 MB | https://smpl-x.is.tue.mpg.de/ (register) |
| PIXIE | 737.8 MB | Auto-download or manual |

### Auto-Generated (First Run)

| Model | Size | Auto-Download |
|-------|------|----------------|
| YOLOv8 | 64 MB | Yes (ultralytics) |

### Total Disk Space Needed
```
Models:           ~1 GB
Dependencies:     ~2 GB
Data & outputs:   ~1 GB
───────────────
Total:            ~4 GB
```

---

## ✅ Success Indicators

### Installation Complete When:
```
✓ SMPL-X Model                      159.5 MB
✓ PIXIE Model Weights               737.8 MB
✓ All requirements met! Pipeline is ready to use.
```

### Inference Success When:
```
[STEP 1] Image Preprocessing ✓
  ✓ Cropped image: outputs\1_cropped_person.png
  ✓ Silhouette: outputs\2_silhouette.png
  ✓ RGBA: outputs\3_rgba.png

[STEP 2] SMPL-X Parameter Prediction ✓
  ✓ Parameters saved: outputs\params.json

PIPELINE COMPLETE ✓
```

### Output Verification:
```python
import json
params = json.load(open('outputs/params.json'))
assert len(params['betas']) == 10
assert len(params['body_pose']) == 63
assert len(params['expression']) == 10
assert 'gender' in params
print("✅ All parameters present and correct!")
```

---

## 🆘 Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: pixielib` | `cd PIXIE && pip install -e . && cd ..` |
| `FileNotFoundError: SMPLX_NEUTRAL_2020.npz` | Download from https://smpl-x.is.tue.mpg.de/ |
| `FileNotFoundError: pixie_model.tar` | Run `python download_pixie_model_improved.py` |
| `CUDA out of memory` | Use `--device cpu` flag |
| `All parameters are 0.0` | Already fixed in current version |
| `ModuleNotFoundError: smplx` | `pip install smplx` |
| Numpy version conflict | `pip install numpy==1.23.5` |

---

## 📊 Output Structure

```
outputs/
├── 1_cropped_person.png    # Input image (preprocessed)
├── 2_silhouette.png        # Silhouette mask
├── 3_rgba.png              # RGBA with transparency
└── params.json             # ← Main output: SMPL-X parameters
    ├── betas (10)
    ├── body_pose (63)
    ├── expression (10)
    ├── global_orient (3)
    ├── jaw_pose (3)
    ├── left_hand_pose (45)
    ├── right_hand_pose (45)
    └── gender
```

---

## 🔗 Important Links

- **PIXIE GitHub:** https://github.com/YadiraF/PIXIE
- **SMPL-X Download:** https://smpl-x.is.tue.mpg.de/
- **YOLOv8:** https://github.com/ultralytics/ultralytics
- **MediaPipe:** https://mediapipe.dev/

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) | Complete step-by-step setup |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Architecture overview |
| [PARAMETER_REFERENCE.py](PARAMETER_REFERENCE.py) | Parameter definitions |
| [README.md](README.md) | Main documentation |

---

## ⏱️ Estimated Times

| Task | Time |
|------|------|
| Clone repo | 30 sec |
| Install dependencies | 3-5 min |
| Download SMPL-X | 3-5 min |
| Download PIXIE | 5-10 min |
| Download YOLOv8 | 30 sec |
| First inference (GPU) | 5-10 sec |
| Subsequent inferences | 2-5 sec |
| **Total setup time** | **15-25 min** |

---

## 🎮 Next Steps After Setup

1. ✅ Installation complete
2. 📷 Place image in `data/raw/`
3. 🚀 Run: `python main.py data/raw/input.png --no-rig --no-fbx`
4. 📊 View: `outputs/params.json`
5. 💻 Use parameters in your application

---

**Ready? Start with [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)** 🚀
