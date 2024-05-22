#!/usr/bin/env python3
"""
Test script to verify image loading functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from core.image_processor import ImageProcessor

def test_image_loading():
    """Test image loading with sample images"""
    processor = ImageProcessor()
    
    # Test with existing images
    test_images = [
        "public/images/photo1756181421.jpg",
        "public/images/photo1756181584.jpg",
        "public/images/photo1756181585.jpg"
    ]
    
    print("🧪 Testing Image Loading Functionality")
    print("=" * 50)
    
    for image_path in test_images:
        print(f"\n📁 Testing: {image_path}")
        
        # Check if file exists
        if not os.path.exists(image_path):
            print(f"❌ File not found: {image_path}")
            continue
        
        # Validate image
        is_valid, error_msg = processor.validate_image(image_path)
        print(f"✅ Validation: {'PASS' if is_valid else 'FAIL'}")
        if not is_valid:
            print(f"   Error: {error_msg}")
            continue
        
        # Load image
        image = processor.load_image(image_path)
        if image is not None:
            print(f"✅ Loading: PASS")
            print(f"   Shape: {image.shape}")
            print(f"   Data type: {image.dtype}")
        else:
            print(f"❌ Loading: FAIL")
    
    print("\n" + "=" * 50)
    print("🎯 Test completed!")

if __name__ == "__main__":
    test_image_loading()
