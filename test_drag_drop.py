#!/usr/bin/env python3
"""
Test script to verify drag and drop functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QLabel
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QDragEnterEvent, QDropEvent, QPixmap

class TestDragDropLabel(QLabel):
    """Test label with drag and drop support"""
    
    imageDropped = pyqtSignal(str)
    
    def __init__(self, text=""):
        super().__init__(text)
        self.setAcceptDrops(True)
        self.setMinimumSize(300, 200)
        self.setStyleSheet("""
            QLabel {
                border: 2px dashed #ccc;
                border-radius: 10px;
                padding: 20px;
                background-color: #f9f9f9;
                color: #666;
                font-size: 14px;
            }
            QLabel:hover {
                border-color: #4CAF50;
                background-color: #f0f8ff;
            }
        """)
        self.setAlignment(Qt.AlignCenter)
        self.setWordWrap(True)
    
    def dragEnterEvent(self, event: QDragEnterEvent):
        print(f"🔍 Drag enter event: {event.mimeData().formats()}")
        if event.mimeData().hasUrls():
            print("✅ Accepting drag with URLs")
            event.accept()
        else:
            print("❌ Ignoring drag - no URLs")
            event.ignore()
    
    def dropEvent(self, event: QDropEvent):
        print("📥 Drop event triggered!")
        urls = event.mimeData().urls()
        print(f"📋 URLs found: {len(urls)}")
        if urls:
            file_path = urls[0].toLocalFile()
            print(f"📁 File path: {file_path}")
            self.imageDropped.emit(file_path)
        else:
            print("❌ No URLs in drop event")

class TestWindow(QMainWindow):
    """Test window for drag and drop"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Drag and Drop Test")
        self.setGeometry(100, 100, 600, 400)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QVBoxLayout(central_widget)
        
        # Instructions
        instructions = QLabel("Drag and drop an image file here to test")
        instructions.setAlignment(Qt.AlignCenter)
        layout.addWidget(instructions)
        
        # Drag and drop area
        self.drop_area = TestDragDropLabel("Drop an image here\n\nSupported formats:\n.jpg, .jpeg, .png, .bmp, .tiff, .tif")
        self.drop_area.imageDropped.connect(self.on_image_dropped)
        layout.addWidget(self.drop_area)
        
        # Status label
        self.status_label = QLabel("Ready for drag and drop")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
    
    def on_image_dropped(self, file_path):
        """Handle dropped image"""
        print(f"🎯 Image dropped: {file_path}")
        self.status_label.setText(f"Image dropped: {os.path.basename(file_path)}")
        
        # Try to load the image
        try:
            import cv2
            image = cv2.imread(file_path)
            if image is not None:
                self.status_label.setText(f"✅ Image loaded: {image.shape}")
                print(f"✅ Image loaded successfully: {image.shape}")
            else:
                self.status_label.setText("❌ Failed to load image")
                print("❌ Failed to load image")
        except Exception as e:
            self.status_label.setText(f"❌ Error: {str(e)}")
            print(f"❌ Error loading image: {e}")

def main():
    """Main function"""
    app = QApplication(sys.argv)
    
    print("🧪 Testing Drag and Drop Functionality")
    print("=" * 50)
    print("📱 Opening test window...")
    print("🎯 Try dragging an image file onto the dashed area")
    
    window = TestWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

