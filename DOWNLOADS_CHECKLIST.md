# Model Downloads Checklist

**Complete guide to downloading all required models and weights.**

---

## 📥 Download Summary

| Model | Size | Required | Auto-Download | Manual Download |
|-------|------|----------|----------------|-----------------|
| **SMPL-X** | 159.5 MB | ✅ Required | ❌ No | ✅ Yes (register) |
| **PIXIE Weights** | 737.8 MB | ✅ Required | ✅ Yes | ✅ Yes |
| **YOLOv8** | 64 MB | ✅ Required | ✅ Yes | ✅ Yes |

**Total Download: ~1 GB**  
**Total Disk Space: ~4-5 GB** (including dependencies)

---

## 🔴 REQUIRED: SMPL-X Model (159.5 MB)

### Step 1: Register
1. Go to: **https://smpl-x.is.tue.mpg.de/**
2. Click "Sign up" or "Register"
3. Fill out the form with institutional affiliation
4. Check email for confirmation link
5. Login to account

### Step 2: Download
1. Login to SMPL-X website
2. Go to "Downloads" section
3. Download file: **`SMPLX_NEUTRAL_2020.npz`** (or `SMPL_X_NEUTRAL.npz`)
4. Wait for download to complete

### Step 3: Place in Project
```bash
# After download, copy to:
PIXIE/data/SMPLX_NEUTRAL_2020.npz
```

**Verify:**
```bash
python -c "import numpy as np; data=np.load('PIXIE/data/SMPLX_NEUTRAL_2020.npz'); print('✓ SMPL-X loaded:', list(data.keys())[:5])"
```

---

## 🟡 RECOMMENDED: PIXIE Model (737.8 MB)

### Option A: Automatic Download (Recommended)
```bash
python download_pixie_model_improved.py
```

This script will:
- Check if model already downloaded
- Download to `PIXIE/data/pixie_model.tar`
- Extract automatically
- Verify integrity

### Option B: Manual Download

#### From Official Source
1. Go to: **https://download.is.tue.mpg.de/projects/pixie/downloads/pixie_model.tar**
2. Download file: `pixie_model.tar` (737.8 MB)
3. Place in: `PIXIE/data/pixie_model.tar`

#### Extract Tar File
```bash
# Windows (PowerShell)
cd PIXIE\data
tar -xf pixie_model.tar

# Linux/macOS
cd PIXIE/data
tar -xf pixie_model.tar
```

**Verify:**
```bash
ls -la PIXIE/data/archive/
```
Should see: `version`, `data/`, `data.pkl`

---

## 🟢 AUTO-DOWNLOADED: YOLOv8 (64 MB)

### Automatic Download
Automatically downloaded on first use by ultralytics:
```bash
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

### Manual Download (Optional)
```bash
# Download YOLOv8 nano model
python -c "from ultralytics import YOLO; model = YOLO('yolov8n.pt')"

# Or download directly from Ultralytics
# wget https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
```

**Location:** `weights/yolov8n.pt` (or auto-cached by ultralytics)

---

## ✅ Verification Checklist

After downloading all models, verify with:

```bash
python check_requirements.py
```

**Expected Output:**
```
Checking SMPL-X Model...
  ✓ SMPL-X Model                      159.5 MB

Checking PIXIE Model Weights...
  ✓ PIXIE Model Weights               737.8 MB

Checking Extra Joints Config...
  ✓ Extra Joints Config                 0.0 MB

Checking Regressors...
  ✓ J14 Regressor                       0.0 MB

======================================================================
✓ All requirements met! Pipeline is ready to use.
```

---

## 🚨 Troubleshooting Downloads

### PIXIE Download Fails
```bash
# Try manual download:
# 1. Download from: https://download.is.tue.mpg.de/projects/pixie/downloads/pixie_model.tar
# 2. Place in: PIXIE/data/pixie_model.tar
# 3. Extract: tar -xf pixie_model.tar
```

### SMPL-X Registration Issues
- Wait 1-2 hours for email confirmation
- Check spam/junk folder
- Try resetting password
- Contact: https://smpl.is.tue.mpg.de/ (similar account)

### Corrupt Download
```bash
# Remove and re-download
rm PIXIE/data/pixie_model.tar
python download_pixie_model_improved.py
```

### Not Enough Disk Space
- Free up 5-10 GB of space
- Delete temporary files: `pip cache purge`
- Use external SSD if needed

---

## 📍 Expected File Structure After Downloads

```
project_root/
├── PIXIE/
│   └── data/
│       ├── pixie_model.tar          ✅ 737.8 MB (downloaded)
│       ├── archive/                 ✅ Extracted tar contents
│       │   ├── version
│       │   ├── data/
│       │   └── data.pkl
│       ├── SMPLX_NEUTRAL_2020.npz   ✅ 159.5 MB (downloaded)
│       ├── smplx_extra_joints.yaml  ✅ Auto-created
│       └── SMPLX_to_J14.pkl         ✅ Auto-created
│
└── weights/
    └── yolov8n.pt                   ✅ Auto-downloaded (64 MB)
```

---

## 🎯 Quick Download Steps

### For Impatient Users (3 steps):

**Step 1: Get SMPL-X**
```bash
# Go to https://smpl-x.is.tue.mpg.de/ and download
# Place in: PIXIE/data/SMPLX_NEUTRAL_2020.npz
```

**Step 2: Get PIXIE**
```bash
python download_pixie_model_improved.py
```

**Step 3: Verify**
```bash
python check_requirements.py
```

---

## 📊 Download Progress Tracking

Create a file to track downloads:

```
☐ SMPL-X model (159.5 MB)
  - Account created: ___________
  - Email confirmed: ___________
  - Downloaded to PIXIE/data/: ___________

☐ PIXIE weights (737.8 MB)
  - Auto-download started: ___________
  - Completed: ___________
  - Extracted: ___________

☐ YOLOv8 model (64 MB)
  - Auto-download on first run: ___________

☐ Verification passed: ___________
```

---

## 💾 Backup & Storage

### Save Models for Later
```bash
# Backup to external drive
cp -r PIXIE/data /mnt/backup/pixie_data
cp weights/yolov8n.pt /mnt/backup/

# Restore
cp -r /mnt/backup/pixie_data PIXIE/data
cp /mnt/backup/yolov8n.pt weights/
```

### Cloud Storage (Optional)
```bash
# Upload to Google Drive (example)
# gsutil -m cp -r PIXIE/data gs://your-bucket/pixie_data
```

---

## 🔄 Re-downloading Models

### Start Fresh
```bash
# Remove all models
rm -rf PIXIE/data/pixie_model.tar PIXIE/data/archive
rm weights/yolov8n.pt

# Re-download
python download_pixie_model_improved.py

# Download SMPL-X again from website
# mv ~/Downloads/SMPLX_NEUTRAL_2020.npz PIXIE/data/

# Verify
python check_requirements.py
```

---

## 📞 Model Download Issues

| Issue | Solution |
|-------|----------|
| Can't register SMPL-X | Try different browser or incognito mode |
| Download times out | Use VPN or try again later |
| File corrupted | Delete and re-download |
| Email not arriving | Check spam, wait 2 hours |
| Registration rejected | Make sure you have institutional affiliation |
| Disk space error | Free up 10 GB+ space |

---

## 🎓 Understanding the Models

### SMPL-X (159.5 MB)
- **What:** Parametric 3D human body model
- **Contains:** 10,475 vertices, 55 joints, 127+ parameters
- **Use:** Defines the 3D body structure
- **License:** Research use only (check website)

### PIXIE (737.8 MB)
- **What:** Neural network trained to predict SMPL-X parameters
- **Contains:** HRNet encoder, regressors, moderators
- **Use:** Predicts body shape and pose from images
- **License:** Research use (check GitHub)

### YOLOv8 (64 MB)
- **What:** Object detection model for finding people in images
- **Contains:** Pre-trained neural network
- **Use:** Detects person bounding box
- **License:** AGPL-3.0 (commercial license available)

---

## ✨ Recommended Download Order

1. **First:** SMPL-X (requires registration, takes longest)
2. **Second:** PIXIE (large file, may take 10-20 mins)
3. **Third:** YOLOv8 (auto-downloaded, just verify)
4. **Verify:** Run `python check_requirements.py`

---

**Once all downloads complete, proceed to [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)** 🚀
