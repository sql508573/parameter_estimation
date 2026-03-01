# Setup Guide: Single Image to Armature 3D Model Pipeline

Complete installation and setup instructions for the SMPL-X prediction and rigging pipeline.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [PIXIE Model Setup](#pixie-model-setup)
4. [SMPL-X Model Setup](#smpl-x-model-setup)
5. [Blender Setup (for rigging)](#blender-setup-for-rigging)
6. [Testing the Pipeline](#testing-the-pipeline)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### System Requirements
- Python 3.8+
- CUDA 11.0+ (for GPU acceleration, optional)
- Blender 3.0+ (for rigging and FBX export, optional but recommended)
- 16GB RAM minimum (32GB+ recommended for GPU)
- 10GB+ free disk space

### Supported Platforms
- ✓ Windows 10/11
- ✓ Linux (Ubuntu 20.04+)
- ✓ macOS (Intel and Apple Silicon, though GPU support varies)

---

## Installation Steps

### Step 1: Clone and Setup Environment

```bash
# Clone the repository (if using git)
cd /path/to/project
git clone <repo-url> single_image_to_armature_3D_model
cd single_image_to_armature_3D_model

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

### Step 2: Install Base Dependencies

```bash
# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install PyTorch (choose your CUDA version)
# For CUDA 11.8:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# For CPU only:
# pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# For other CUDA versions, see: https://pytorch.org/get-started/locally/
```

### Step 3: Install Core Dependencies

```bash
# Install requirements (excluding PIXIE for now)
pip install -r requirements.txt
```

### Step 4: Install PIXIE

PIXIE must be installed from source. Choose **one** of the following methods:

#### Method A: Install from GitHub (Recommended)

```bash
# Clone PIXIE repository
git clone https://github.com/YadiraF/PIXIE.git
cd PIXIE

# Install in development mode
pip install -e .

# Return to main project
cd ..
```

#### Method B: Direct Installation (if Method A has issues)

```bash
# Install dependencies manually
pip install scikit-image
pip install git+https://github.com/YadiraF/PIXIE.git
```

#### Verify PIXIE Installation

```bash
python -c "import pixie; print('PIXIE installed successfully')"
```

If this fails, see [Troubleshooting](#troubleshooting).

---

## PIXIE Model Setup

PIXIE requires pretrained model weights. These are automatically downloaded on first use, but you can pre-download them.

### Automatic Download (Recommended)

The first time you run inference, PIXIE will automatically download model weights (~500MB) to `~/.pixie/` or the directory specified.

```bash
# This will trigger automatic download on first inference
python main.py data/raw/sample.jpg
```

### Manual Download (Optional)

If automatic download fails, manually download:

1. Download from: [Google Drive PIXIE Model](https://drive.google.com/file/d/1L0nzvNiUfZlKSTJ_KU7nF-2cZzJJJV-h/view?usp=sharing)

2. Extract to your project:
```bash
# Extract to pixie_models directory
unzip PIXIE.tar -d pixie_models/
```

### Verify Model Download

```bash
# Creates predictor and checks for models
python -c "from core.inference import SMPLXPredictor; p = SMPLXPredictor()"
```

---

## SMPL-X Model Setup

SMPL-X model weights are required for mesh generation and Blender export.

### Download SMPL-X Models

1. Register at: https://smpl-x.is.tue.mpg.de/

2. Download model files:
   - Download "SMPL-X-1.1" package
   - Contains `SMPLX_MALE.npz`, `SMPLX_FEMALE.npz`, `SMPLX_NEUTRAL.npz`

3. Organize into `models/` directory:
```
models/
├── smplx/
│   ├── SMPLX_NEUTRAL.npz
│   ├── SMPLX_MALE.npz
│   ├── SMPLX_FEMALE.npz
│   └── SMPLX_NEUTRAL.pkl
├── smpl/
│   ├── SMPL_MALE.npz
│   ├── SMPL_FEMALE.npz
│   └── SMPL_NEUTRAL.npz
└── J_regressor_mano_LEFT.npy
```

### Verify Models

```bash
# Check if models are accessible
python -c "import smplx; m = smplx.create('models/', model_type='smplx', gender='neutral'); print('SMPL-X ready')"
```

---

## Blender Setup (for rigging)

Required for the full pipeline including armature rigging and FBX export.

### Install Blender

1. Download: https://www.blender.org/download/
   - Recommended: Blender 3.5+ LTS for stability
   - Install to a standard location (e.g., `C:\Program Files\Blender Foundation\Blender 3.5\`)

2. Add Blender to PATH:
   ```bash
   # Windows:
   # Edit System Environment Variables → PATH → Add Blender bin directory
   
   # Linux:
   # sudo apt install blender
   
   # macOS:
   # brew install blender
   ```

### Verify Blender Installation

```bash
# Test Blender command
blender --version

# Test Blender Python
blender --background -c "python" --script-text -e "import bpy; print('Blender Python OK')"
```

### Enable Rigify Addon

Rigify is built-in to Blender but must be enabled:

1. Open Blender GUI
2. Edit → Preferences → Add-ons
3. Search for "Rigify"
4. Check the checkbox to enable
5. Save preferences

Alternatively, enable via script (done automatically in pipeline):
```python
import bpy
bpy.ops.preferences.addon_enable(module='rigify')
```

### Install SMPL-X Blender Add-on (Optional)

For direct mesh generation in Blender:

```bash
# Clone SMPL-X Blender addon
git clone https://github.com/YadiraF/SMPL-X.git smplx_blender_addon

# Or download pre-built Blender addon if available
```

---

## Testing the Pipeline

### Test 1: Check Dependencies

```bash
python -c "
import torch
import smplx
import cv2
import mediapipe
from ultralytics import YOLO
from core.inference import SMPLXPredictor
print('✓ All dependencies installed')
"
```

### Test 2: Preprocessing Only

Test image preprocessing without inference:

```python
from core.preprocessing.process_silhouette import PreprocessingPipeline
import cv2

pipeline = PreprocessingPipeline()
img = cv2.imread('data/raw/sample.jpg')

# Test pipeline steps
enhanced = pipeline.quality_enhancement(img)
bbox = pipeline.object_detection(enhanced)
cropped = pipeline.image_cropper(enhanced, bbox)
rgba, silhouette = pipeline.background_removal(cropped)

print("Preprocessing successful!")
```

### Test 3: PIXIE Inference

```bash
# Run inference on a test image
python main.py data/raw/sample.jpg --output-dir test_outputs

# Check output
ls test_outputs/
# Should show: params.json, cropped_person.png, silhouette.png, rgba.png
```

### Test 4: Full Pipeline with Blender

If Blender is installed:

```bash
# Full pipeline including rigging
python main.py data/raw/sample.jpg --output-dir test_outputs

# Check final outputs
ls test_outputs/
# Should include: params_rigged.blend, params_rigged.fbx
```

---

## Configuration

### Custom Model Directories

Edit paths in your script or pass as arguments:

```python
from core.inference import SMPLXPredictor

# Custom paths
predictor = SMPLXPredictor(
    model_dir='custom_pixie_models/',  # Where PIXIE weights are stored
    device='cuda',  # 'cuda' or 'cpu'
)
```

### GPU/CPU Mode

```python
# Automatic (detects CUDA if available)
from core.inference import SMPLXPredictor
predictor = SMPLXPredictor()  # Auto-detects

# Force CPU
predictor = SMPLXPredictor(device='cpu')

# Force CUDA
predictor = SMPLXPredictor(device='cuda')
```

### Output Directory

```bash
# Default: outputs/
python main.py image.jpg

# Custom:
python main.py image.jpg --output-dir my_outputs/
```

---

## Troubleshooting

### "PIXIE not found / No module named 'pixie'"

**Solution:**
```bash
# Reinstall PIXIE from source
git clone https://github.com/YadiraF/PIXIE.git
cd PIXIE
pip install -e .
cd ..

# Or, if the above fails, install dependencies manually:
pip install scikit-image
pip install opencv-python
pip install tensorflow  # May be required by some PIXIE versions
```

### "CUDA out of memory" during inference

**Solutions:**
1. Use CPU instead: `python main.py image.jpg --device cpu`
2. Reduce batch size (if applicable)
3. Increase GPU memory with: `export CUDA_LAUNCH_BLOCKING=1`
4. Use a smaller model or crop image further

### "No person detected in image"

**Solutions:**
1. Ensure image is a clear frontal or 3/4 view of a person
2. Try a higher quality image (minimum 512×512 recommended)
3. Check YOLO model is loaded: `weights/yolov8n.pt`
4. Manual crop and adjust margins:
   ```python
   pipeline.image_cropper(img, bbox, margin=50)  # Increase margin
   ```

### "Blender command not found"

**Solutions:**
1. Windows: Add Blender to PATH
   - Control Panel → System → Environment Variables
   - Add: `C:\Program Files\Blender Foundation\Blender 3.5\bin`

2. Linux: Install from package manager
   ```bash
   sudo apt update && sudo apt install blender
   ```

3. macOS: Use Homebrew
   ```bash
   brew install blender
   ```

4. Alternative: Specify full path:
   ```bash
   /Applications/Blender.app/Contents/MacOS/Blender --background ...
   ```

### "Rigify addon not found" in Blender script

**Solutions:**
1. Update Blender (Rigify included in 3.0+)
2. Manually enable in GUI: Edit → Preferences → Add-ons → Rigify
3. Force enable in script:
   ```python
   import addon_utils
   addon_utils.enable('rigify', default_set=True, persistent=True)
   ```

### "numpy version conflict"

**Solution:**
```bash
# Ensure numpy < 1.24
pip install "numpy<1.24.0"

# If issues persist, reinstall everything:
pip uninstall -y numpy smplx chumpy
pip install numpy<1.24.0 smplx chumpy
```

### "Out of Memory / assertion error" with OpenCV

**Solution:**
```bash
# Install specific OpenCV version
pip uninstall -y opencv-python
pip install "opencv-python==4.8.0.74"
```

### "RuntimeError: CUDA is not available" but GPU exists

**Solutions:**
```bash
# Check CUDA availability
python -c "import torch; print(torch.cuda.is_available()); print(torch.cuda.get_device_name())"

# Reinstall torch with correct CUDA
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Or use CPU:
python main.py image.jpg --device cpu
```

---

## Performance Tips

### Speed Optimization

1. **GPU mode**: Use CUDA for 5-10x speedup
   ```bash
   python main.py image.jpg  # Auto-detects GPU
   ```

2. **Batch processing**: Process multiple images
   ```python
   for image in image_list:
       predictor.predict(image)
   ```

3. **Model caching**: Keep predictor in memory
   ```python
   predictor = SMPLXPredictor()
   for image in images:
       predictor.predict(image)  # Reuses loaded model
   ```

### Memory Optimization

1. **Lower resolution input**: Crop image to person first
2. **Disable face prediction** if not needed:
   ```python
   predictor = SMPLXPredictor(use_face=False)
   ```
3. **Use CPU if GPU memory is <4GB**

---

## Production Deployment

### Docker Setup (Optional)

```dockerfile
FROM nvidia/cuda:11.8.0-devel-ubuntu22.04

WORKDIR /app
COPY . /app

RUN apt-get update && apt-get install -y python3-pip
RUN pip install -r requirements.txt
RUN git clone https://github.com/YadiraF/PIXIE.git && cd PIXIE && pip install -e .

CMD ["python", "main.py"]
```

Build and run:
```bash
docker build -t smplx-pipeline .
docker run --gpus all -v /path/to/images:/app/inputs smplx-pipeline main.py /app/inputs/sample.jpg
```

---

## Support & Resources

- **PIXIE GitHub**: https://github.com/YadiraF/PIXIE
- **SMPL-X**: https://smpl-x.is.tue.mpg.de/
- **Blender Rigify**: https://docs.blender.org/manual/en/latest/addons/rigging/rigify/index.html
- **PyTorch**: https://pytorch.org/

---

## Version Information

Tested with:
- Python 3.10
- PyTorch 2.0+
- SMPL-X 1.1
- Blender 3.5+ LTS
- PIXIE (latest from GitHub)
- CUDA 11.8 / 12.1

---

For additional issues or questions, check the GitHub issues or create a new one with:
- OS and Python version
- Error message (full traceback)
- Steps to reproduce
- Screenshot (for visual issues)
