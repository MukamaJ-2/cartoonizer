#!/usr/bin/env python3
"""
Test script to verify GUI file dialog functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication, QFileDialog, QMessageBox
from PyQt5.QtCore import Qt

def test_file_dialog():
    """Test the file dialog functionality"""
    app = QApplication(sys.argv)
    
    print("🧪 Testing GUI File Dialog")
    print("=" * 50)
    
    # Test open file dialog
    print("\n📁 Testing Open File Dialog...")
    print("Please select an image file to test...")
    
    file_path, _ = QFileDialog.getOpenFileName(
        None, 
        "Select Image (Test)",
        "",
        "Image Files (*.jpg *.jpeg *.png *.bmp *.tiff *.tif);;JPEG Files (*.jpg *.jpeg);;PNG Files (*.png);;All Files (*)"
    )
    
    if file_path:
        print(f"✅ File selected: {file_path}")
        
        # Test if file exists and is readable
        if os.path.exists(file_path):
            print(f"✅ File exists: {os.path.getsize(file_path)} bytes")
            
            # Try to validate as image
            try:
                import cv2
                image = cv2.imread(file_path)
                if image is not None:
                    print(f"✅ Image loaded successfully: {image.shape}")
                else:
                    print("❌ Image could not be loaded")
            except Exception as e:
                print(f"❌ Error loading image: {e}")
        else:
            print("❌ File does not exist")
    else:
        print("ℹ️ No file selected (dialog cancelled)")
    
    print("\n" + "=" * 50)
    print("🎯 File dialog test completed!")

if __name__ == "__main__":
    test_file_dialog()
