# 🚀 For GitHub Cloners - Complete Setup Guide

This is your starting point after cloning from GitHub. **Read this file first.**

---

## ⚡ The Absolute Quickest Start (3 steps, 15 mins)

```bash
# 1. Setup environment
git clone <repo>
cd single_image_to_armature_3D_model
python -m venv venv
venv\Scripts\activate

# 2. Install everything
pip install --upgrade pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install -r requirements.txt
git clone https://github.com/YadiraF/PIXIE.git && cd PIXIE && pip install -e . && cd ..

# 3. Download models & run
# A. Download SMPL-X from https://smpl-x.is.tue.mpg.de/ (register) → place in PIXIE/data/
# B. Auto-download PIXIE: python download_pixie_model_improved.py
# C. Run: python main.py data/raw/photo.jpg --no-rig --no-fbx
```

---

## 📚 Full Documentation Index

After cloning, you'll see many `.md` files. Here's what each one does:

### 🎯 **MOST IMPORTANT FILES**

| File | Read First? | Purpose |
|------|-------------|---------|
| **[INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)** | ✅ YES | Complete step-by-step setup (30 mins) |
| **[QUICK_START.md](QUICK_START.md)** | ✅ YES | 5-minute quick reference |
| **[DOWNLOADS_CHECKLIST.md](DOWNLOADS_CHECKLIST.md)** | ✅ YES | How to download models |
| **[DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)** | ✅ YES | Navigation guide for all docs |

### 📖 **SUPPORTING DOCS**

| File | Purpose |
|------|---------|
| [README.md](README.md) | Project overview & features |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Architecture & folder guide |
| [PARAMETER_REFERENCE.py](PARAMETER_REFERENCE.py) | Output parameters explained |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | Older guide (kept for reference) |
| [START_HERE.md](START_HERE.md) | Alternative starting point |
| [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) | Technical implementation notes |

---

## 🎯 Choose Your Path

### Path A: "I Just Want It to Work" ⚡
**Time: 15-20 minutes**

1. Read: [QUICK_START.md](QUICK_START.md) (5 min)
2. Follow: [DOWNLOADS_CHECKLIST.md](DOWNLOADS_CHECKLIST.md) (10 min)
3. Run: `python main.py image.jpg --no-rig --no-fbx`
4. Done! ✅

### Path B: "I Want Full Understanding" 📖
**Time: 1 hour**

1. Read: [README.md](README.md) (5 min)
2. Follow: [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) step-by-step (30 min)
3. Get models: [DOWNLOADS_CHECKLIST.md](DOWNLOADS_CHECKLIST.md) (20 min)
4. Understand: [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) (10 min)
5. Done! ✅

### Path C: "I Want to Modify/Extend It" 💻
**Time: 1.5-2 hours**

1. Setup: [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) (30 min)
2. Study: [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) (15 min)
3. Explore: [PARAMETER_REFERENCE.py](PARAMETER_REFERENCE.py) (15 min)
4. Review: Source files in `core/` folder (20 min)
5. Modify & test (30 min)
6. Done! ✅

---

## 📱 Step-by-Step (Beginner)

### Step 1: Read This File ✓
(You're reading it now!)

### Step 2: Clone & Setup (5 mins)
```bash
git clone <repo>
cd single_image_to_armature_3D_model

# Create virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate    # macOS/Linux
```

### Step 3: Install Dependencies (5 mins)
```bash
pip install --upgrade pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install -r requirements.txt

git clone https://github.com/YadiraF/PIXIE.git
cd PIXIE
pip install -e .
cd ..
```

### Step 4: Download Models (10-20 mins)
👉 **Read: [DOWNLOADS_CHECKLIST.md](DOWNLOADS_CHECKLIST.md)**

**Summary:**
- Download SMPL-X from https://smpl-x.is.tue.mpg.de/ (register first)
- Place: `PIXIE/data/SMPLX_NEUTRAL_2020.npz`
- Auto-download PIXIE: `python download_pixie_model_improved.py`
- Verify: `python check_requirements.py`

### Step 5: Run Test (2 mins)
```bash
python main.py data/raw/input.png --no-rig --no-fbx
```

### Step 6: Check Output (1 min)
```bash
cat outputs/params.json
```

**Total time: ~30 minutes** ✅

---

## 💡 What to Know

### Key Facts
- ✅ Projects runs on **Python 3.8+**
- ✅ Works on **Windows, macOS, Linux**
- ✅ **GPU recommended** (10x faster) but CPU works
- ✅ Input: **Any photo of a person**
- ✅ Output: **SMPL-X parameters** (shape, pose, expression)
- ✅ Models: **~1 GB total download**

### What You Get
```json
{
  "betas": [...10 shape params...],
  "body_pose": [...63 pose params...],
  "expression": [...10 expression params...],
  "global_orient": [...3 rotation params...],
  "jaw_pose": [...3 jaw params...],
  "left_hand_pose": [...45 left hand params...],
  "right_hand_pose": [...45 right hand params...],
  "gender": "neutral|male|female"
}
```

### Time Estimates
| Task | Time |
|------|------|
| Clone + Setup | 5 min |
| Install Dependencies | 5 min |
| Download Models | 15 min |
| First Inference (GPU) | 5 sec |
| **Total** | **~30 min** |

---

## ✅ Verification Checklist

After setup, verify everything works:

```bash
# 1. Check models are present
python check_requirements.py
# Should show: ✓ All requirements met!

# 2. Check PIXIE import works
python -c "from pixielib.pixie import PIXIE; print('✓ PIXIE OK')"

# 3. Check SMPL-X import works
python -c "import smplx; print('✓ SMPL-X OK')"

# 4. Run test inference
python main.py PIXIE/TestSamples/body/person.jpg --no-rig --no-fbx
# Should complete without errors
```

---

## 🎮 Next Steps After Setup

### Option A: Use Default Sample
```bash
python main.py PIXIE/TestSamples/body/person.jpg --no-rig --no-fbx
cat outputs/params.json
```

### Option B: Use Your Own Photo
```bash
# 1. Put your photo in data/raw/
cp /path/to/photo.jpg data/raw/input.png

# 2. Run
python main.py data/raw/input.png --no-rig --no-fbx

# 3. Get output
cat outputs/params.json
```

### Option C: Full Pipeline (requires Blender)
```bash
# If you have Blender 3.5+ installed
pip install bpy

# Run full pipeline
python main.py data/raw/input.jpg
# Outputs: params.json, params.obj, params_rigged.blend, params_rigged.fbx
```

---

## 🆘 Common Issues (Quick Fixes)

| Problem | Solution |
|---------|----------|
| "PIXIE not found" | `cd PIXIE && pip install -e . && cd ..` |
| "SMPL-X not found" | Download from https://smpl-x.is.tue.mpg.de/ |
| "PIXIE weights missing" | `python download_pixie_model_improved.py` |
| "CUDA out of memory" | Use `--device cpu` flag |
| "All parameters 0.0" | Already fixed in current version |
| Import errors | Make sure venv is activated |
| Python version error | Use Python 3.8 or higher |

**For more issues:** See [INSTALLATION_GUIDE.md#troubleshooting](INSTALLATION_GUIDE.md#🔍-troubleshooting)

---

## 📞 Getting Help

1. **Can't install?** → [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)
2. **Can't download models?** → [DOWNLOADS_CHECKLIST.md](DOWNLOADS_CHECKLIST.md)
3. **Want to understand it?** → [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
4. **Need quick reference?** → [QUICK_START.md](QUICK_START.md)
5. **All else fails?** → [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)

---

## 🌟 Pro Tips

### Tip 1: Use GPU
Your GPU is 10-50x faster. Install CUDA and use:
```bash
# Check: nvidia-smi
# Install: https://developer.nvidia.com/cuda-downloads
```

### Tip 2: Batch Multiple Images
Script to process multiple photos:
```python
import os
import json
from pathlib import Path
from main import SingleImageTo3DPipeline

pipeline = SingleImageTo3DPipeline()
for img in Path('data/raw/').glob('*.jpg'):
    print(f"Processing {img}...")
    pipeline.run_full_pipeline(str(img))
```

### Tip 3: Use Output in Unity
The FBX file is ready for Unity Humanoid animator:
```
1. Import params_rigged.fbx into Unity
2. Configure Humanoid rigging
3. Use with Mecanim animator
```

### Tip 4: Custom Parameters
Modify SMPL-X parameters and regenerate:
```python
import json
import smplx

params = json.load(open('outputs/params.json'))
params['betas'][0] = 2.0  # Make more muscular

# Generate new model with modified params
model = smplx.create(...)
verts = model(...).vertices
```

---

## 📚 Learn More

### About SMPL-X
- **Paper:** https://arxiv.org/abs/1809.02144
- **Website:** https://smpl-x.is.tue.mpg.de/
- **GitHub:** https://github.com/vchoutas/smplx

### About PIXIE
- **Paper:** https://arxiv.org/abs/2106.08601
- **GitHub:** https://github.com/YadiraF/PIXIE
- **Documentation:** https://pixie.readthedocs.io/

### About YOLOv8
- **Website:** https://docs.ultralytics.com/
- **GitHub:** https://github.com/ultralytics/ultralytics

---

## 🎯 You Are Here

```
📦 Clone (You just did this!)
  ↓
📖 Read this file (You're reading it!)
  ↓
🔧 Choose your path above (20 mins)
  ↓
✅ Complete installation (30 mins)
  ↓
🚀 Run your first inference (1 sec)
  ↓
🎉 Success! (You have params.json)
```

---

## 🎬 Ready?

**Pick your path:**
- ⚡ Quick: [QUICK_START.md](QUICK_START.md)
- 📖 Complete: [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)
- 📥 Models: [DOWNLOADS_CHECKLIST.md](DOWNLOADS_CHECKLIST.md)
- 🗂️ Structure: [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- 📚 All Docs: [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)

**Let's go! 🚀**
