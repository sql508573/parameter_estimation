#!/usr/bin/env python3
"""
SMPL-X Parameter Prediction Module.

This module provides inference using PIXIE (Parametric Inference of eXpressive gaze and Expression)
to predict SMPL-X parameters from a single image.

Installation:
    1. Clone PIXIE: git clone https://github.com/YadiraF/PIXIE.git
    2. Install: cd PIXIE && pip install -e .
    3. Download model weights (see download_pixie_model function)

Usage:
    predictor = SMPLXPredictor(model_dir='pixie_models/')
    result = predictor.predict('image.png')
    # result contains: betas, global_orient, body_pose, left_hand_pose, 
    #                  right_hand_pose, expression, jaw_pose
"""

import os
import sys
import json
import warnings
from pathlib import Path
from typing import Dict, Tuple, Optional, Union
import numpy as np
import cv2
import torch
from PIL import Image

# Suppress deprecation warnings
warnings.filterwarnings('ignore', category=UserWarning)
warnings.filterwarnings('ignore', category=FutureWarning)

# Add PIXIE to path - PIXIE uses 'pixielib' as the module name
_pixie_local = Path(__file__).parent.parent.parent / 'PIXIE'
if _pixie_local.exists() and str(_pixie_local) not in sys.path:
    sys.path.insert(0, str(_pixie_local))
    print(f"[SETUP] Added PIXIE path: {_pixie_local}")


class SMPLXPredictor:
    """
    SMPL-X parameter predictor using PIXIE model.
    
    This class handles:
    - Loading pretrained PIXIE models
    - Image preprocessing and normalization
    - Inference on CPU or GPU
    - Parameter extraction and formatting
    - Error handling and validation
    """
    
    def __init__(
        self,
        model_dir: str = 'pixie_models/',
        device: Optional[str] = None,
        use_face: bool = True,
        use_body: bool = True,
    ):
        """
        Initialize SMPL-X predictor.
        
        Args:
            model_dir: Directory containing PIXIE model weights
            device: 'cuda' or 'cpu'. Auto-detect if None.
            use_face: Whether to predict face parameters
            use_body: Whether to predict body parameters
            
        Raises:
            ImportError: If PIXIE is not installed
            FileNotFoundError: If model weights are not found
        """
        self.model_dir = Path(model_dir)
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self.use_face = use_face
        self.use_body = use_body
        
        print(f"[PIXIE] Using device: {self.device}")
        
        # Try to import PIXIE
        try:
            # PIXIE class is in pixielib.pixie module (not pixielib.models)
            from pixielib.pixie import PIXIE as PIXIE_Model
            from pixielib.utils import util
            self.PIXIE_Model = PIXIE_Model
            self.util = util
            print("[PIXIE] Using PIXIE from: local installation (pixielib.pixie)")
        except ImportError as e:
            raise ImportError(
                "PIXIE not found. Make sure:\n"
                "  1. PIXIE folder is cloned: git clone https://github.com/YadiraF/PIXIE.git\n"
                "  2. Dependencies installed: pip install scikit-image face-alignment yacs ninja\n"
                "  3. PIXIE folder is in project root\n"
                f"Original error: {e}"
            )
        
        # Ensure model directory exists
        self.model_dir.mkdir(parents=True, exist_ok=True)
        
        # Load model
        self.model = self._load_model()
        self._prepare_model()
    
    def _load_model(self) -> torch.nn.Module:
        """Load PIXIE model with weights."""
        print("[PIXIE] Loading model...")
        
        try:
            # Initialize PIXIE model with device (PIXIE handles device internally)
            model = self.PIXIE_Model(device=self.device)
            print("[PIXIE] Model loaded successfully")
            return model
        except FileNotFoundError as e:
            if 'SMPLX_NEUTRAL_2020.npz' in str(e):
                raise FileNotFoundError(
                    "SMPL-X model file not found: SMPLX_NEUTRAL_2020.npz\n"
                    "You must download it from: https://smpl-x.is.tue.mpg.de/\n"
                    "1. Register at the website\n"
                    "2. Download the '2020 NEUTRAL' model\n"
                    "3. Extract SMPLX_NEUTRAL_2020.npz to: PIXIE/data/\n"
                    "Or run: python download_smplx_model.py"
                )
            else:
                raise
        except Exception as e:
            print(f"[PIXIE] Model load error: {e}")
            # Continue anyway - model might work despite initialization issues
            try:
                return self.PIXIE_Model(device=self.device)
            except:
                raise RuntimeError(f"Failed to load PIXIE model: {e}")
    
    def _prepare_model(self):
        """Prepare model for inference."""
        # PIXIE is not a standard PyTorch module, it's a wrapper class
        # Check if model has eval() method (standard nn.Module)
        if hasattr(self.model, 'eval'):
            self.model.eval()
        
        # Try to set all internal models to eval mode
        if hasattr(self.model, 'nets'):
            # If model has 'nets' attribute (dict of internal models)
            for net in self.model.nets.values():
                if hasattr(net, 'eval'):
                    net.eval()
        
        # Disable gradient computation for the whole model
        if hasattr(self.model, 'parameters'):
            for param in self.model.parameters():
                param.requires_grad = False
    
    def _preprocess_image(self, image_path: Union[str, Path]) -> Tuple[torch.Tensor, np.ndarray]:
        """
        Preprocess image for PIXIE inference.
        
        Args:
            image_path: Path to input image (PNG/JPG)
            
        Returns:
            Tuple of (torch tensor for model, original numpy array)
            
        Raises:
            FileNotFoundError: If image not found
            ValueError: If image cannot be read
        """
        image_path = Path(image_path)
        
        if not image_path.exists():
            raise FileNotFoundError(f"Image not found: {image_path}")
        
        # Read image
        try:
            # Try using PIL first (better color handling)
            img_pil = Image.open(image_path).convert('RGB')
            img_np = np.array(img_pil)
        except Exception as e:
            # Fallback to cv2
            try:
                img_np = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
                if img_np is None:
                    raise ValueError("Image is None after cv2.imread")
                img_np = cv2.cvtColor(img_np, cv2.COLOR_BGR2RGB)
            except Exception as e2:
                raise ValueError(f"Cannot read image {image_path}: {e2}")
        
        # Normalize to [0, 1]
        if img_np.dtype == np.uint8:
            img_np = img_np.astype(np.float32) / 255.0
        else:
            img_np = img_np.astype(np.float32)
        
        # Resize image to standard size for PIXIE/HRNet
        # PIXIE/HRNet requires input size of 224x224 (hardcoded in config)
        target_size = 224
        h, w = img_np.shape[:2]
        
        if h != target_size or w != target_size:
            try:
                from PIL import Image as PILImage
                img_pil = PILImage.fromarray((img_np * 255).astype(np.uint8))
                # Resize to 224x224 using bilinear interpolation
                img_pil = img_pil.resize((target_size, target_size), PILImage.BILINEAR)
                img_np = np.array(img_pil) / 255.0
            except:
                # Fallback to cv2 resize
                img_np = cv2.resize(img_np, (target_size, target_size), interpolation=cv2.INTER_LINEAR)
        
        # Convert to tensor and add batch dimension
        # Ensure float32 dtype (not float64)
        img_tensor = torch.from_numpy(img_np).float()  # Cast to float32
        img_tensor = img_tensor.permute(2, 0, 1).unsqueeze(0)
        img_tensor = img_tensor.to(self.device)
        
        return img_tensor, img_np
    
    @torch.no_grad()
    def predict(self, image_path: Union[str, Path]) -> Dict[str, Union[list, str]]:
        """
        Predict SMPL-X parameters from image.
        
        Args:
            image_path: Path to input image
            
        Returns:
            Dictionary containing:
            - betas: Shape parameters (10 floats)
            - global_orient: Global rotation (3 floats)
            - body_pose: Body pose (63 floats = 21 joints × 3)
            - left_hand_pose: Left hand pose (15 floats = 15 joints × 1 or 45 floats)
            - right_hand_pose: Right hand pose (15 floats or 45 floats)
            - expression: Facial expression (10 floats)
            - jaw_pose: Jaw rotation (3 floats)
            - gender: Predicted gender ('male', 'female', 'neutral')
        """
        print(f"[PIXIE] Processing image: {image_path}")
        
        # Preprocess image
        img_tensor, img_np = self._preprocess_image(image_path)
        
        # Inference using PIXIE's encode/decode API
        try:
            with torch.no_grad():
                # Prepare input data in PIXIE format
                # img_tensor is already [batch, channels, height, width] from preprocessing
                batch = {
                    'image': img_tensor,  # Already batched, don't unsqueeze again
                    'image_hd': img_tensor,  # Use same for HD
                }
                
                # Encode: extract features from image
                # body_only=True: skip head/hand region cropping (causes CUDA issues with joint bounds)
                param_dict = self.model.encode(
                    {'body': batch},
                    threthold=True,  # Note: PIXIE has a typo in parameter name
                    keep_local=True,
                    copy_and_paste=False,
                    body_only=True  # Skip head/hand cropping
                )
                
                # Extract body parameters from encoder output
                body_code = param_dict.get('body', {})
                
                # Decode: convert codes to SMPL-X 3D mesh (for visualization)
                predictions = self.model.decode(body_code, param_type='body')
                
                # IMPORTANT: The actual SMPL-X parameters are in body_code, not predictions!
                # Map PIXIE parameter names to SMPL-X standard names
                predictions['betas'] = body_code.get('shape', torch.zeros(1, 10))
                predictions['expression'] = body_code.get('exp', torch.zeros(1, 10))
                predictions['global_orient'] = body_code.get('global_pose', torch.zeros(1, 3))
                predictions['body_pose'] = body_code.get('body_pose', torch.zeros(1, 63))
                predictions['jaw_pose'] = body_code.get('jaw_pose', torch.zeros(1, 3))
                predictions['left_hand_pose'] = body_code.get('left_hand_pose', torch.zeros(1, 45))
                predictions['right_hand_pose'] = body_code.get('right_hand_pose', torch.zeros(1, 45))
        
        except Exception as e:
            print(f"[PIXIE] Inference error details: {e}")
            import traceback
            traceback.print_exc()
            raise RuntimeError(f"Inference failed: {e}")
        
        # Extract parameters
        result = self._extract_parameters(predictions)
        
        print(f"[PIXIE] Prediction complete. Shape (betas): {len(result['betas'])}")
        
        return result
    
    def _extract_parameters(self, predictions: Dict) -> Dict[str, Union[list, str]]:
        """
        Extract SMPL-X parameters from PIXIE predictions.
        
        Args:
            predictions: Raw output from PIXIE model
            
        Returns:
            Formatted SMPL-X parameters dictionary
        """
        result = {}
        
        # Helper function to safely extract and convert tensors
        def extract_param(key: str, source_dict: Dict, default_shape: int = None) -> list:
            """Extract param from predictions dict, convert to list."""
            if key in source_dict:
                val = source_dict[key]
                if isinstance(val, torch.Tensor):
                    val = val.detach().cpu().numpy()
                if isinstance(val, np.ndarray):
                    val = val.squeeze().flatten()
                    return val.tolist()
                return val if isinstance(val, list) else [val]
            return [0.0] * (default_shape or 1)
        
        # Extract shape parameters (betas)
        if 'betas' in predictions:
            betas = extract_param('betas', predictions)
            # Ensure we have 10 shape parameters
            if len(betas) < 10:
                betas = (betas + [0.0] * 10)[:10]
            result['betas'] = betas[:10]
        else:
            result['betas'] = [0.0] * 10
        
        # Extract expression
        if 'expression' in predictions:
            expr = extract_param('expression', predictions)
            if len(expr) < 10:
                expr = (expr + [0.0] * 10)[:10]
            result['expression'] = expr[:10]
        else:
            result['expression'] = [0.0] * 10
        
        # Extract jaw pose
        if 'jaw_pose' in predictions:
            jaw = extract_param('jaw_pose', predictions)
            if len(jaw) < 3:
                jaw = (jaw + [0.0] * 3)[:3]
            result['jaw_pose'] = jaw[:3]
        else:
            result['jaw_pose'] = [0.0, 0.0, 0.0]
        
        # Extract body pose
        if 'body_pose' in predictions:
            body = extract_param('body_pose', predictions)
            if len(body) < 63:  # 21 joints × 3
                body = (body + [0.0] * 63)[:63]
            result['body_pose'] = body[:63]
        else:
            result['body_pose'] = [0.0] * 63
        
        # Extract right hand pose
        if 'right_hand_pose' in predictions:
            rhand = extract_param('right_hand_pose', predictions)
            if len(rhand) < 45:  # 15 joints × 3
                rhand = (rhand + [0.0] * 45)[:45]
            result['right_hand_pose'] = rhand[:45]
        else:
            result['right_hand_pose'] = [0.0] * 45
        
        # Extract left hand pose
        if 'left_hand_pose' in predictions:
            lhand = extract_param('left_hand_pose', predictions)
            if len(lhand) < 45:  # 15 joints × 3
                lhand = (lhand + [0.0] * 45)[:45]
            result['left_hand_pose'] = lhand[:45]
        else:
            result['left_hand_pose'] = [0.0] * 45
        
        # Extract global orientation (if available)
        if 'global_orient' in predictions:
            globo = extract_param('global_orient', predictions)
            if len(globo) < 3:
                globo = (globo + [0.0] * 3)[:3]
            result['global_orient'] = globo[:3]
        else:
            result['global_orient'] = [0.0, 0.0, 0.0]
        
        # Extract translation if available
        if 'transl' in predictions or 'translation' in predictions:
            key = 'transl' if 'transl' in predictions else 'translation'
            trans = extract_param(key, predictions)
            if len(trans) < 3:
                trans = (trans + [0.0] * 3)[:3]
            result['transl'] = trans[:3]
        else:
            result['transl'] = [0.0, 0.0, 0.0]
        
        # Gender (default to neutral if not available)
        result['gender'] = 'neutral'
        if 'gender' in predictions:
            gender_val = predictions['gender']
            if isinstance(gender_val, str):
                result['gender'] = gender_val
            elif isinstance(gender_val, (int, np.integer)):
                result['gender'] = ['female', 'male', 'neutral'][int(gender_val) % 3]
        
        return result
    
    def predict_and_save(
        self,
        image_path: Union[str, Path],
        output_path: Union[str, Path] = 'outputs/params.json'
    ) -> Dict[str, Union[list, str]]:
        """
        Predict SMPL-X parameters and save to JSON.
        
        Args:
            image_path: Path to input image
            output_path: Where to save the JSON file
            
        Returns:
            Dictionary of predicted parameters
        """
        result = self.predict(image_path)
        
        # Ensure output directory exists
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Save to JSON
        with open(output_path, 'w') as f:
            json.dump(result, f, indent=4)
        
        print(f"[PIXIE] Parameters saved to: {output_path}")
        
        return result


def download_pixie_model(model_dir: str = 'pixie_models/') -> bool:
    """
    Download PIXIE model weights (if not already present).
    
    This is typically handled automatically by the PIXIE library,
    but you can call this manually to ensure weights are available.
    
    Args:
        model_dir: Directory to store model weights
        
    Returns:
        True if successful or already present, False otherwise
    """
    model_dir = Path(model_dir)
    model_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"[PIXIE] Checking for model weights in {model_dir}...")
    
    # Check if weights already exist
    expected_files = ['PIXIE.tar', 'pixie_model.tar', 'pixie.tar']
    for fname in expected_files:
        fpath = model_dir / fname
        if fpath.exists():
            print(f"[PIXIE] Model weights found: {fpath}")
            return True
    
    print(
        "[PIXIE] Model weights not found.\n"
        "The PIXIE library will attempt automatic download on first inference.\n"
        "Alternatively, download manually from: https://drive.google.com/file/d/1L0nzvNiUfZlKSTJ_KU7nF-2cZzJJJV-h/view?usp=sharing"
    )
    
    return False


def validate_output_format(result: Dict) -> bool:
    """
    Validate that prediction output meets requirements.
    
    Args:
        result: Dictionary from predict()
        
    Returns:
        True if valid, raises ValueError otherwise
    """
    required_keys = [
        'betas', 'global_orient', 'body_pose',
        'left_hand_pose', 'right_hand_pose', 'expression', 'jaw_pose'
    ]
    
    for key in required_keys:
        if key not in result:
            raise ValueError(f"Missing required key: {key}")
        
        if not isinstance(result[key], list):
            raise ValueError(f"{key} must be a list")
        
        if len(result[key]) == 0:
            raise ValueError(f"{key} is empty")
    
    # Validate shapes
    expected_shapes = {
        'betas': 10,
        'global_orient': 3,
        'body_pose': 63,
        'left_hand_pose': (15, 45),  # Can be either
        'right_hand_pose': (15, 45),
        'expression': 10,
        'jaw_pose': 3,
    }
    
    for key, expected in expected_shapes.items():
        actual = len(result[key])
        if isinstance(expected, tuple):
            if actual not in expected:
                raise ValueError(f"{key} has {actual} elements, expected {expected}")
        else:
            if actual != expected:
                raise ValueError(f"{key} has {actual} elements, expected {expected}")
    
    return True


if __name__ == '__main__':
    """
    Example usage:
        python predict_smplx.py <image_path> [output_json_path]
    """
    if len(sys.argv) < 2:
        print("Usage: python predict_smplx.py <image_path> [output_json_path]")
        print("Example: python predict_smplx.py data/raw/person.png outputs/params.json")
        sys.exit(1)
    
    image_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else 'outputs/params.json'
    
    try:
        predictor = SMPLXPredictor(model_dir='pixie_models/')
        result = predictor.predict_and_save(image_path, output_path)
        validate_output_format(result)
        print("[SUCCESS] SMPL-X prediction completed!")
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        sys.exit(1)
