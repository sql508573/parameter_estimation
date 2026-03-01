#!/usr/bin/env python3
"""
Single Image to Armature 3D Model Pipeline.

Complete workflow:
1. Preprocess image (quality enhancement, person detection, background removal)
2. Predict SMPL-X parameters from image using PIXIE
3. Export SMPL-X mesh and rig with Blender Rigify
4. Generate final FBX for game engines

Usage:
    python main.py <image_path> [--output-dir outputs] [--gender neutral] [--no-rig]
"""

import os
import sys
import json
import argparse
import subprocess
from pathlib import Path
from typing import Dict, Optional, Tuple
import warnings

import torch
import cv2

# Import from local modules
from core.preprocessing.process_silhouette import PreprocessingPipeline
from core.inference.predict_smplx import SMPLXPredictor, validate_output_format

warnings.filterwarnings('ignore', category=UserWarning)


class SingleImageTo3DPipeline:
    """
    Complete pipeline from single image to rigged 3D model.
    
    Performs:
    1. Image preprocessing (quality enhancement, detection, background removal)
    2. SMPL-X parameter prediction (shape, pose, expression)
    3. 3D mesh generation and export
    4. Armature rigging with Blender Rigify (optional)
    5. Unity FBX export (optional)
    """
    
    def __init__(
        self,
        output_dir: str = 'outputs',
        pixie_model_dir: str = 'pixie_models/',
        smplx_model_dir: str = 'models/',
        yolo_model: str = 'weights/yolov8n.pt',
        device: Optional[str] = None,
    ):
        """
        Initialize the pipeline.
        
        Args:
            output_dir: Directory for output files
            pixie_model_dir: Directory with PIXIE model weights
            smplx_model_dir: Directory with SMPL-X model weights
            yolo_model: Path to YOLO detector weights
            device: 'cuda' or 'cpu'. Auto-detect if None.
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.pixie_model_dir = pixie_model_dir
        self.smplx_model_dir = smplx_model_dir
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        
        print(f"\n{'='*60}")
        print(f"Single Image to Armature 3D Model Pipeline")
        print(f"Device: {self.device}")
        print(f"Output: {self.output_dir}")
        print(f"{'='*60}\n")
        
        # Initialize modules
        self.preprocessor = None
        self.predictor = None
    
    def _init_preprocessor(self, yolo_model: str):
        """Lazy-load preprocessing pipeline."""
        if self.preprocessor is None:
            try:
                print("[PIPELINE] Initializing preprocessing pipeline...")
                self.preprocessor = PreprocessingPipeline(yolo_model=yolo_model)
                print("[PIPELINE] ✓ Preprocessor ready")
            except Exception as e:
                raise RuntimeError(f"Failed to initialize preprocessor: {e}")
    
    def _init_predictor(self):
        """Lazy-load PIXIE predictor."""
        if self.predictor is None:
            try:
                print("[PIPELINE] Initializing SMPL-X predictor (PIXIE)...")
                self.predictor = SMPLXPredictor(
                    model_dir=self.pixie_model_dir,
                    device=self.device
                )
                print("[PIPELINE] ✓ Predictor ready")
            except Exception as e:
                raise RuntimeError(f"Failed to initialize predictor: {e}")
    
    def preprocess_image(self, image_path: str) -> Tuple[str, str]:
        """
        Preprocess image: enhance quality, detect person, remove background.
        
        Args:
            image_path: Path to input image
            
        Returns:
            Tuple of (cropped_image_path, silhouette_path)
        """
        print("\n[STEP 1] Image Preprocessing")
        print("-" * 60)
        
        image_path = Path(image_path)
        if not image_path.exists():
            raise FileNotFoundError(f"Image not found: {image_path}")
        
        self._init_preprocessor(yolo_model='weights/yolov8n.pt')
        
        # Read image
        img = cv2.imread(str(image_path))
        if img is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        print(f"  Input: {image_path}")
        print(f"  Size: {img.shape}")
        
        # Quality enhancement
        print("  → Enhancing image quality...")
        enhanced = self.preprocessor.quality_enhancement(img)
        
        # Object detection
        print("  → Detecting person...")
        bbox = self.preprocessor.object_detection(enhanced)
        if bbox is None:
            raise RuntimeError("No person detected in image")
        
        # Crop to person
        print("  → Cropping to person...")
        cropped = self.preprocessor.image_cropper(enhanced, bbox)
        
        # Background removal
        print("  → Removing background...")
        rgba, silhouette = self.preprocessor.background_removal(cropped)
        
        # Save preprocessed outputs
        cropped_path = self.output_dir / '1_cropped_person.png'
        silhouette_path = self.output_dir / '2_silhouette.png'
        rgba_path = self.output_dir / '3_rgba.png'
        
        cv2.imwrite(str(cropped_path), cropped)
        cv2.imwrite(str(silhouette_path), silhouette * 255)
        cv2.imwrite(str(rgba_path), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))
        
        print(f"  ✓ Cropped image: {cropped_path}")
        print(f"  ✓ Silhouette: {silhouette_path}")
        print(f"  ✓ RGBA: {rgba_path}")
        
        return str(cropped_path), str(silhouette_path)
    
    def predict_smplx_params(self, image_path: str) -> Tuple[Dict, str]:
        """
        Predict SMPL-X parameters from image.
        
        Args:
            image_path: Path to input image (preferably preprocessed)
            
        Returns:
            Tuple of (params_dict, json_path)
        """
        print("\n[STEP 2] SMPL-X Parameter Prediction")
        print("-" * 60)
        
        image_path = Path(image_path)
        if not image_path.exists():
            raise FileNotFoundError(f"Image not found: {image_path}")
        
        self._init_predictor()
        
        # Predict
        params = self.predictor.predict(str(image_path))
        
        # Validate
        try:
            validate_output_format(params)
        except ValueError as e:
            raise ValueError(f"Invalid prediction output: {e}")
        
        # Save parameters
        params_path = self.output_dir / 'params.json'
        with open(params_path, 'w') as f:
            json.dump(params, f, indent=4)
        
        print(f"  ✓ Parameters saved: {params_path}")
        print(f"  ✓ Gender: {params['gender']}")
        print(f"  ✓ Betas shape: {len(params['betas'])}")
        print(f"  ✓ Expression: {len(params['expression'])}")
        
        return params, str(params_path)
    
    def export_obj_and_joints(
        self,
        params_path: str,
        gender: Optional[str] = None,
    ) -> Tuple[str, str]:
        """
        Export SMPL-X mesh to OBJ and joints to JSON using Blender.
        
        Args:
            params_path: Path to parameters JSON
            gender: Override gender if needed
            
        Returns:
            Tuple of (obj_path, joints_path)
        """
        print("\n[STEP 3] SMPL-X Mesh Export")
        print("-" * 60)
        
        params_path = Path(params_path)
        if not params_path.exists():
            raise FileNotFoundError(f"Parameters file not found: {params_path}")
        
        # Load params to get gender if not specified
        with open(params_path, 'r') as f:
            params = json.load(f)
        
        if gender is None:
            gender = params.get('gender', 'neutral')
        
        # Update params with gender if provided
        params['gender'] = gender
        with open(params_path, 'w') as f:
            json.dump(params, f, indent=4)
        
        # Call Blender script to export OBJ and joints
        export_script = Path(__file__).parent / 'core' / 'rigged_model_generation' / 'export_smplx_obj.py'
        joints_script = Path(__file__).parent / 'core' / 'rigged_model_generation' / 'export_smplx_joints.py'
        
        if not export_script.exists():
            print(f"  [WARN] Export script not found, skipping OBJ export")
            return None, None
        
        # Export OBJ
        try:
            print(f"  → Exporting OBJ mesh...")
            cmd = [
                'blender', '--background', '--python',
                str(export_script), '--',
                str(params_path), 'params'
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            
            obj_path = self.output_dir / 'params.obj'
            print(f"  ✓ OBJ exported: {obj_path}")
        except Exception as e:
            print(f"  [WARN] OBJ export failed: {e}")
            obj_path = None
        
        # Export joints
        try:
            print(f"  → Exporting joint positions...")
            cmd = [
                'blender', '--background', '--python',
                str(joints_script), '--',
                str(params_path)
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            
            joints_path = self.output_dir / 'params_joints.json'
            print(f"  ✓ Joints exported: {joints_path}")
        except Exception as e:
            print(f"  [WARN] Joint export failed: {e}")
            joints_path = None
        
        return str(obj_path) if obj_path else None, str(joints_path) if joints_path else None
    
    def rig_with_rigify(
        self,
        obj_path: str,
        joints_path: str,
        output_blend: Optional[str] = None,
    ) -> Optional[str]:
        """
        Rig mesh using Blender Rigify.
        
        Args:
            obj_path: Path to OBJ mesh
            joints_path: Path to joints JSON
            output_blend: Output .blend file path
            
        Returns:
            Path to rigged blend file or None if failed
        """
        print("\n[STEP 4] Armature Rigging (Rigify)")
        print("-" * 60)
        
        obj_path = Path(obj_path)
        joints_path = Path(joints_path)
        
        if not obj_path.exists():
            raise FileNotFoundError(f"OBJ not found: {obj_path}")
        if not joints_path.exists():
            raise FileNotFoundError(f"Joints not found: {joints_path}")
        
        if output_blend is None:
            output_blend = str(self.output_dir / 'params_rigged.blend')
        
        # Call Blender rigging script
        rig_script = Path(__file__).parent / 'core' / 'rigged_model_generation' / 'rig_smplx_with_rigify.py'
        
        if not rig_script.exists():
            print(f"  [WARN] Rigging script not found, skipping rigging")
            return None
        
        try:
            print(f"  → Rigging mesh with Rigify (this may take a minute)...")
            cmd = [
                'blender', '--background', '--python',
                str(rig_script), '--',
                str(joints_path), str(obj_path), output_blend
            ]
            subprocess.run(cmd, check=True, capture_output=True, timeout=300)
            
            print(f"  ✓ Rigged blend file: {output_blend}")
            return output_blend
        except subprocess.TimeoutExpired:
            print(f"  [WARN] Rigging timed out (>5 minutes)")
            return None
        except Exception as e:
            print(f"  [WARN] Rigging failed: {e}")
            return None
    
    def export_unity_fbx(
        self,
        blend_path: str,
        output_fbx: Optional[str] = None,
    ) -> Optional[str]:
        """
        Export rigged Blender file to Unity FBX.
        
        Args:
            blend_path: Path to rigged .blend file
            output_fbx: Output FBX path
            
        Returns:
            Path to exported FBX or None if failed
        """
        print("\n[STEP 5] Unity FBX Export")
        print("-" * 60)
        
        blend_path = Path(blend_path)
        
        if not blend_path.exists():
            raise FileNotFoundError(f"Blend file not found: {blend_path}")
        
        if output_fbx is None:
            output_fbx = str(self.output_dir / 'params_rigged.fbx')
        
        # Call FBX export script
        fbx_script = Path(__file__).parent / 'core' / 'rigged_model_generation' / 'export_blend_to_unity_fbx.py'
        
        if not fbx_script.exists():
            print(f"  [WARN] FBX export script not found")
            return None
        
        try:
            print(f"  → Exporting to FBX...")
            cmd = [
                'blender', '--background', '--python',
                str(fbx_script), '--',
                str(blend_path)
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            
            print(f"  ✓ FBX exported: {output_fbx}")
            return output_fbx
        except Exception as e:
            print(f"  [WARN] FBX export failed: {e}")
            return None
    
    def run_full_pipeline(
        self,
        image_path: str,
        gender: str = 'neutral',
        skip_rigging: bool = False,
        skip_fbx: bool = False,
    ) -> Dict[str, Optional[str]]:
        """
        Run complete pipeline: preprocess → predict → export → rig → fbx.
        
        Args:
            image_path: Input image path
            gender: 'male', 'female', or 'neutral'
            skip_rigging: Skip Blender rigging step
            skip_fbx: Skip FBX export step
            
        Returns:
            Dictionary with output file paths
        """
        results = {}
        
        try:
            # Step 1: Preprocess
            cropped_path, silhouette_path = self.preprocess_image(image_path)
            results['cropped_image'] = cropped_path
            results['silhouette'] = silhouette_path
            
            # Step 2: Predict SMPL-X parameters
            params, params_path = self.predict_smplx_params(cropped_path)
            results['params_json'] = params_path
            
            # Step 3: Export OBJ and joints (requires Blender)
            try:
                obj_path, joints_path = self.export_obj_and_joints(params_path, gender=gender)
                results['obj'] = obj_path
                results['joints_json'] = joints_path
            except Exception as e:
                print(f"\n[WARN] Mesh export skipped: {e}")
                results['obj'] = None
                results['joints_json'] = None
            
            # Step 4: Rig (optional)
            if not skip_rigging and obj_path and joints_path:
                try:
                    blend_path = self.rig_with_rigify(obj_path, joints_path)
                    results['rigged_blend'] = blend_path
                except Exception as e:
                    print(f"\n[WARN] Rigging skipped: {e}")
                    results['rigged_blend'] = None
            else:
                results['rigged_blend'] = None
            
            # Step 5: FBX export (optional)
            if not skip_fbx and results['rigged_blend']:
                try:
                    fbx_path = self.export_unity_fbx(results['rigged_blend'])
                    results['fbx'] = fbx_path
                except Exception as e:
                    print(f"\n[WARN] FBX export skipped: {e}")
                    results['fbx'] = None
            else:
                results['fbx'] = None
            
            # Success summary
            print("\n" + "=" * 60)
            print("PIPELINE COMPLETE ✓")
            print("=" * 60)
            print(f"\nOutputs in: {self.output_dir}\n")
            for key, path in results.items():
                if path:
                    print(f"  ✓ {key:20s}: {path}")
            
            return results
        
        except Exception as e:
            print(f"\n[ERROR] Pipeline failed: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)


def main():
    """Command-line interface."""
    parser = argparse.ArgumentParser(
        description='Single image to rigged 3D model pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic: preprocess and predict
  python main.py data/raw/person.png
  
  # Specify output directory and gender
  python main.py data/raw/person.png --output-dir outputs --gender female
  
  # Skip Blender steps (preprocess + PIXIE only)
  python main.py data/raw/person.png --no-rig --no-fbx
        """
    )
    
    parser.add_argument('image', help='Input image path (PNG/JPG)')
    parser.add_argument(
        '--output-dir',
        default='outputs',
        help='Output directory (default: outputs)'
    )
    parser.add_argument(
        '--gender',
        choices=['male', 'female', 'neutral'],
        default='neutral',
        help='SMPL-X gender (default: neutral)'
    )
    parser.add_argument(
        '--no-rig',
        action='store_true',
        help='Skip Blender rigging step'
    )
    parser.add_argument(
        '--no-fbx',
        action='store_true',
        help='Skip FBX export step'
    )
    parser.add_argument(
        '--device',
        choices=['cuda', 'cpu'],
        default=None,
        help='Device (default: auto-detect)'
    )
    
    args = parser.parse_args()
    
    # Create pipeline and run
    pipeline = SingleImageTo3DPipeline(
        output_dir=args.output_dir,
        device=args.device
    )
    
    pipeline.run_full_pipeline(
        image_path=args.image,
        gender=args.gender,
        skip_rigging=args.no_rig,
        skip_fbx=args.no_fbx,
    )


if __name__ == '__main__':
    main()