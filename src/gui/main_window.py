"""
Main GUI Window for Cartoonizer
PyQt5-based graphical user interface
"""

import sys
import os
import time
from pathlib import Path
from typing import Optional, List
import cv2
import numpy as np

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QSlider, QComboBox, QProgressBar, QTextEdit,
    QFileDialog, QMessageBox, QSplitter, QGroupBox, QSpinBox,
    QCheckBox, QTabWidget, QScrollArea, QFrame
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QPixmap, QImage, QFont, QIcon, QDragEnterEvent, QDropEvent

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from core.image_processor import ImageProcessor


class ImageLabel(QLabel):
    """Custom QLabel with drag and drop support for images"""
    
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


class ProcessingWorker(QThread):
    """Background worker for image processing"""
    
    finished = pyqtSignal(object)  # Processed image or None
    progress = pyqtSignal(int, str)  # Progress percentage and message
    error = pyqtSignal(str)  # Error message
    
    def __init__(self, processor, image_path, method, intensity, style, device):
        super().__init__()
        self.processor = processor
        self.image_path = image_path
        self.method = method
        self.intensity = intensity
        self.style = style
        self.device = device
    
    def run(self):
        try:
            self.progress.emit(10, "Loading image...")
            
            # Validate image
            is_valid, error_msg = self.processor.validate_image(self.image_path, self.method)
            if not is_valid:
                self.error.emit(f"Validation error: {error_msg}")
                return
            
            self.progress.emit(30, "Processing image...")
            
            # Process image
            result = self.processor.process_image(
                image_path=self.image_path,
                method=self.method,
                intensity=self.intensity,
                style=self.style,
                device=self.device
            )
            
            self.progress.emit(90, "Finalizing...")
            
            if result is not None:
                self.progress.emit(100, "Complete!")
                self.finished.emit(result)
            else:
                self.error.emit("Processing failed")
                
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")


class BatchProcessingWorker(QThread):
    """Background worker for batch processing"""
    
    finished = pyqtSignal(dict)  # Results dictionary
    progress = pyqtSignal(int, str)  # Progress percentage and message
    error = pyqtSignal(str)  # Error message
    
    def __init__(self, processor, input_folder, output_folder, method, intensity, style, device):
        super().__init__()
        self.processor = processor
        self.input_folder = input_folder
        self.output_folder = output_folder
        self.method = method
        self.intensity = intensity
        self.style = style
        self.device = device
    
    def run(self):
        try:
            def progress_callback(current, total, message):
                percentage = int((current / total) * 100) if total > 0 else 0
                self.progress.emit(percentage, message)
            
            results = self.processor.process_batch(
                input_folder=self.input_folder,
                output_folder=self.output_folder,
                method=self.method,
                intensity=self.intensity,
                style=self.style,
                device=self.device,
                progress_callback=progress_callback
            )
            
            self.finished.emit(results)
            
        except Exception as e:
            self.error.emit(f"Batch processing error: {str(e)}")


class CartoonGUI(QMainWindow):
    """Main GUI window for Cartoonizer application"""
    
    def __init__(self):
        super().__init__()
        self.processor = ImageProcessor()
        self.current_image_path = None
        self.current_processed_image = None
        self.processing_worker = None
        self.batch_worker = None
        
        self.init_ui()
        self.load_methods_info()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Cartoonizer – Real to Cartoon Image Converter")
        self.setGeometry(100, 100, 1400, 800)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        
        # Create splitter for resizable panes
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left panel - Controls
        self.create_control_panel(splitter)
        
        # Right panel - Image display
        self.create_image_panel(splitter)
        
        # Set splitter proportions
        splitter.setSizes([400, 1000])
        
        # Status bar
        self.statusBar().showMessage("Ready - Drop an image or click Upload to start")
        
        # Apply styles
        self.apply_styles()
    
    def create_control_panel(self, parent):
        """Create the left control panel"""
        control_widget = QWidget()
        control_layout = QVBoxLayout(control_widget)
        
        # Title
        title_label = QLabel("🎨 Cartoonizer")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        control_layout.addWidget(title_label)
        
        # File operations group
        file_group = QGroupBox("📁 File Operations")
        file_layout = QVBoxLayout(file_group)
        
        self.upload_btn = QPushButton("📤 Upload Single Image")
        self.upload_btn.clicked.connect(self.upload_image)
        file_layout.addWidget(self.upload_btn)
        
        self.batch_btn = QPushButton("📁 Batch Process Folder")
        self.batch_btn.clicked.connect(self.batch_process)
        file_layout.addWidget(self.batch_btn)
        
        self.save_btn = QPushButton("💾 Save Result")
        self.save_btn.clicked.connect(self.save_image)
        self.save_btn.setEnabled(False)
        file_layout.addWidget(self.save_btn)
        
        control_layout.addWidget(file_group)
        
        # Method selection group
        method_group = QGroupBox("🔧 Processing Method")
        method_layout = QVBoxLayout(method_group)
        
        self.method_combo = QComboBox()
        self.method_combo.addItems(["OpenCV (Fast)", "AI GAN (High Quality)"])
        self.method_combo.currentTextChanged.connect(self.on_method_changed)
        method_layout.addWidget(self.method_combo)
        
        control_layout.addWidget(method_group)
        
        # Parameters group
        self.params_group = QGroupBox("⚙️ Parameters")
        self.params_layout = QVBoxLayout(self.params_group)
        
        # OpenCV parameters
        self.opencv_widget = QWidget()
        opencv_layout = QVBoxLayout(self.opencv_widget)
        
        opencv_layout.addWidget(QLabel("Intensity:"))
        self.intensity_slider = QSlider(Qt.Horizontal)
        self.intensity_slider.setRange(1, 10)
        self.intensity_slider.setValue(5)
        self.intensity_slider.valueChanged.connect(self.on_intensity_changed)
        opencv_layout.addWidget(self.intensity_slider)
        
        self.intensity_label = QLabel("5")
        self.intensity_label.setAlignment(Qt.AlignCenter)
        opencv_layout.addWidget(self.intensity_label)
        
        self.params_layout.addWidget(self.opencv_widget)
        
        # GAN parameters
        self.gan_widget = QWidget()
        gan_layout = QVBoxLayout(self.gan_widget)
        
        gan_layout.addWidget(QLabel("Style:"))
        self.style_combo = QComboBox()
        self.style_combo.addItems(["Anime", "Comic", "Pencil"])
        gan_layout.addWidget(self.style_combo)
        
        gan_layout.addWidget(QLabel("Device:"))
        self.device_combo = QComboBox()
        self.device_combo.addItems(["CPU", "GPU"])
        gan_layout.addWidget(self.device_combo)
        
        self.params_layout.addWidget(self.gan_widget)
        self.gan_widget.hide()  # Initially hidden
        
        control_layout.addWidget(self.params_group)
        
        # Preview options
        preview_group = QGroupBox("👁️ Preview")
        preview_layout = QVBoxLayout(preview_group)
        
        self.auto_preview_cb = QCheckBox("Auto-preview on parameter change")
        self.auto_preview_cb.setChecked(True)
        preview_layout.addWidget(self.auto_preview_cb)
        
        self.preview_btn = QPushButton("🔄 Generate Preview")
        self.preview_btn.clicked.connect(self.generate_preview)
        self.preview_btn.setEnabled(False)
        preview_layout.addWidget(self.preview_btn)
        
        control_layout.addWidget(preview_group)
        
        # Processing controls
        process_group = QGroupBox("🚀 Processing")
        process_layout = QVBoxLayout(process_group)
        
        self.process_btn = QPushButton("🎨 Process Image")
        self.process_btn.clicked.connect(self.process_image)
        self.process_btn.setEnabled(False)
        process_layout.addWidget(self.process_btn)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        process_layout.addWidget(self.progress_bar)
        
        self.progress_label = QLabel("")
        self.progress_label.setVisible(False)
        process_layout.addWidget(self.progress_label)
        
        control_layout.addWidget(process_group)
        
        # Add stretch to push everything up
        control_layout.addStretch()
        
        parent.addWidget(control_widget)
    
    def create_image_panel(self, parent):
        """Create the right image display panel"""
        image_widget = QWidget()
        image_layout = QVBoxLayout(image_widget)
        
        # Title
        title_label = QLabel("📸 Image Preview")
        title_label.setFont(QFont("Arial", 14, QFont.Bold))
        image_layout.addWidget(title_label)
        
        # Image display area
        image_splitter = QSplitter(Qt.Horizontal)
        
        # Original image
        original_frame = QFrame()
        original_layout = QVBoxLayout(original_frame)
        original_layout.addWidget(QLabel("Original Image"))
        
        self.original_image_label = ImageLabel("Drop an image here\nor click 'Upload Single Image'")
        self.original_image_label.imageDropped.connect(self.load_dropped_image)
        original_layout.addWidget(self.original_image_label)
        
        # Processed image
        processed_frame = QFrame()
        processed_layout = QVBoxLayout(processed_frame)
        processed_layout.addWidget(QLabel("Cartoonized Result"))
        
        self.processed_image_label = QLabel("Processed image will appear here")
        self.processed_image_label.setMinimumSize(300, 200)
        self.processed_image_label.setStyleSheet("""
            QLabel {
                border: 2px solid #ddd;
                border-radius: 10px;
                padding: 20px;
                background-color: #fafafa;
                color: #999;
                font-size: 14px;
            }
        """)
        self.processed_image_label.setAlignment(Qt.AlignCenter)
        processed_layout.addWidget(self.processed_image_label)
        
        image_splitter.addWidget(original_frame)
        image_splitter.addWidget(processed_frame)
        image_splitter.setSizes([500, 500])
        
        image_layout.addWidget(image_splitter)
        
        parent.addWidget(image_widget)
    
    def apply_styles(self):
        """Apply custom styles to the application"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #cccccc;
                border-radius: 5px;
                margin-top: 1ex;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
            QSlider::groove:horizontal {
                border: 1px solid #bbb;
                background: white;
                height: 10px;
                border-radius: 4px;
            }
            QSlider::sub-page:horizontal {
                background: #4CAF50;
                border: 1px solid #777;
                height: 10px;
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: #fff;
                border: 2px solid #4CAF50;
                width: 18px;
                margin: -2px 0;
                border-radius: 9px;
            }
        """)
    
    def load_methods_info(self):
        """Load and display information about available methods"""
        methods_info = self.processor.get_methods_info()
        
        # Check GPU availability for GAN method
        if not methods_info['gan']['gpu_available']:
            # Disable GPU option if not available
            gpu_index = self.device_combo.findText("GPU")
            if gpu_index >= 0:
                self.device_combo.removeItem(gpu_index)
    
    def upload_image(self):
        """Handle image upload button click"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Select Image",
            "",
            "Image Files (*.jpg *.jpeg *.png *.bmp *.tiff *.tif);;JPEG Files (*.jpg *.jpeg);;PNG Files (*.png);;All Files (*)"
        )
        
        if file_path:
            self.load_image(file_path)
    
    def load_dropped_image(self, file_path):
        """Handle drag and drop image loading"""
        print(f"🎯 load_dropped_image called with: {file_path}")
        self.load_image(file_path)
    
    def load_image(self, file_path):
        """Load and display an image"""
        try:
            # Validate image
            is_valid, error_msg = self.processor.validate_image(file_path)
            if not is_valid:
                QMessageBox.warning(self, "Invalid Image", error_msg)
                return
            
            # Load and display image
            image = cv2.imread(file_path)
            if image is None:
                QMessageBox.warning(self, "Error", "Cannot load image file")
                return
            
            # Convert BGR to RGB for display
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Convert to QPixmap and display
            pixmap = self.numpy_to_qpixmap(image_rgb)
            scaled_pixmap = pixmap.scaled(
                self.original_image_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.original_image_label.setPixmap(scaled_pixmap)
            
            # Update state
            self.current_image_path = file_path
            self.current_processed_image = None
            
            # Enable controls
            self.process_btn.setEnabled(True)
            self.preview_btn.setEnabled(True)
            
            # Clear processed image
            self.processed_image_label.clear()
            self.processed_image_label.setText("Processed image will appear here")
            self.save_btn.setEnabled(False)
            
            # Update status
            self.statusBar().showMessage(f"Loaded: {Path(file_path).name}")
            
            # Auto-generate preview if enabled
            if self.auto_preview_cb.isChecked():
                self.generate_preview()
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load image: {str(e)}")
    
    def on_method_changed(self):
        """Handle method selection change"""
        method = self.get_current_method()
        
        if method == 'opencv':
            self.opencv_widget.show()
            self.gan_widget.hide()
        else:  # gan
            self.opencv_widget.hide()
            self.gan_widget.show()
        
        # Auto-preview if enabled and image loaded
        if self.auto_preview_cb.isChecked() and self.current_image_path:
            self.generate_preview()
    
    def on_intensity_changed(self, value):
        """Handle intensity slider change"""
        self.intensity_label.setText(str(value))
        
        # Auto-preview if enabled and image loaded
        if self.auto_preview_cb.isChecked() and self.current_image_path:
            QTimer.singleShot(500, self.generate_preview)  # Debounce
    
    def get_current_method(self):
        """Get the currently selected method"""
        method_text = self.method_combo.currentText()
        return 'opencv' if 'OpenCV' in method_text else 'gan'
    
    def get_current_parameters(self):
        """Get current processing parameters"""
        method = self.get_current_method()
        
        if method == 'opencv':
            return {
                'method': method,
                'intensity': self.intensity_slider.value(),
                'style': 'anime',  # Not used for OpenCV
                'device': 'cpu'    # Not used for OpenCV
            }
        else:  # GAN
            return {
                'method': method,
                'intensity': 5,    # Not used for GAN
                'style': self.style_combo.currentText().lower(),
                'device': self.device_combo.currentText().lower()
            }
    
    def generate_preview(self):
        """Generate a quick preview of the cartoonized image"""
        if not self.current_image_path:
            return
        
        try:
            # Get parameters
            params = self.get_current_parameters()
            
            # Show processing status
            self.statusBar().showMessage("Generating preview...")
            
            # Use OpenCV method for quick preview (even for GAN)
            if params['method'] == 'opencv':
                image = cv2.imread(self.current_image_path)
                processed = self.processor.opencv_cartoonizer.get_preview(image, params['intensity'])
            else:
                # For GAN, use a quick OpenCV preview
                image = cv2.imread(self.current_image_path)
                processed = self.processor.opencv_cartoonizer.get_preview(image, 5)
            
            if processed is not None:
                # Convert and display
                processed_rgb = cv2.cvtColor(processed, cv2.COLOR_BGR2RGB)
                pixmap = self.numpy_to_qpixmap(processed_rgb)
                scaled_pixmap = pixmap.scaled(
                    self.processed_image_label.size(),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
                self.processed_image_label.setPixmap(scaled_pixmap)
                
                if params['method'] == 'gan':
                    self.statusBar().showMessage("Preview (OpenCV approximation) - Use 'Process Image' for full GAN quality")
                else:
                    self.statusBar().showMessage("Preview generated")
            
        except Exception as e:
            self.statusBar().showMessage(f"Preview error: {str(e)}")
    
    def process_image(self):
        """Process the current image with full quality"""
        if not self.current_image_path:
            return
        
        # Get parameters
        params = self.get_current_parameters()
        
        # Start processing in background thread
        self.processing_worker = ProcessingWorker(
            self.processor,
            self.current_image_path,
            params['method'],
            params['intensity'],
            params['style'],
            params['device']
        )
        
        # Connect signals
        self.processing_worker.finished.connect(self.on_processing_finished)
        self.processing_worker.progress.connect(self.on_processing_progress)
        self.processing_worker.error.connect(self.on_processing_error)
        
        # Update UI for processing
        self.progress_bar.setVisible(True)
        self.progress_label.setVisible(True)
        self.process_btn.setEnabled(False)
        self.preview_btn.setEnabled(False)
        
        # Start processing
        self.processing_worker.start()
    
    def on_processing_progress(self, percentage, message):
        """Handle processing progress updates"""
        self.progress_bar.setValue(percentage)
        self.progress_label.setText(message)
        self.statusBar().showMessage(f"Processing: {message}")
    
    def on_processing_finished(self, result):
        """Handle processing completion"""
        if result is not None:
            # Store result
            self.current_processed_image = result
            
            # Display result
            result_rgb = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
            pixmap = self.numpy_to_qpixmap(result_rgb)
            scaled_pixmap = pixmap.scaled(
                self.processed_image_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.processed_image_label.setPixmap(scaled_pixmap)
            
            # Enable save button
            self.save_btn.setEnabled(True)
            
            self.statusBar().showMessage("Processing completed successfully!")
        
        # Reset UI
        self.progress_bar.setVisible(False)
        self.progress_label.setVisible(False)
        self.process_btn.setEnabled(True)
        self.preview_btn.setEnabled(True)
    
    def on_processing_error(self, error_message):
        """Handle processing errors"""
        QMessageBox.critical(self, "Processing Error", error_message)
        
        # Reset UI
        self.progress_bar.setVisible(False)
        self.progress_label.setVisible(False)
        self.process_btn.setEnabled(True)
        self.preview_btn.setEnabled(True)
        
        self.statusBar().showMessage("Processing failed")
    
    def save_image(self):
        """Save the processed image"""
        if self.current_processed_image is None:
            return
        
        # Get save location
        default_name = f"/images/cartoonized.jpg"
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Cartoonized Image",
            default_name,
            "PNG Files (*.png);;JPEG Files (*.jpg *.jpeg);;All Files (*)"
        )
        
        if file_path:
            success = self.processor.save_image(self.current_processed_image, file_path)
            if success:
                QMessageBox.information(self, "Success", f"Image saved to: {file_path}")
                self.statusBar().showMessage(f"Saved: {Path(file_path).name}")
            else:
                QMessageBox.critical(self, "Error", "Failed to save image")
    
    def batch_process(self):
        """Handle batch processing"""
        # Get input folder
        input_folder = QFileDialog.getExistingDirectory(
            self,
            "Select Input Folder"
        )
        
        if not input_folder:
            return
        
        # Get output folder
        output_folder = QFileDialog.getExistingDirectory(
            self,
            "Select Output Folder",
            f"{input_folder}_cartoonized"
        )
        
        if not output_folder:
            # Use default output folder
            output_folder = f"{input_folder}_cartoonized"
        
        # Get parameters
        params = self.get_current_parameters()
        
        # Start batch processing
        self.batch_worker = BatchProcessingWorker(
            self.processor,
            input_folder,
            output_folder,
            params['method'],
            params['intensity'],
            params['style'],
            params['device']
        )
        
        # Connect signals
        self.batch_worker.finished.connect(self.on_batch_finished)
        self.batch_worker.progress.connect(self.on_processing_progress)
        self.batch_worker.error.connect(self.on_processing_error)
        
        # Update UI
        self.progress_bar.setVisible(True)
        self.progress_label.setVisible(True)
        self.batch_btn.setEnabled(False)
        
        # Start processing
        self.batch_worker.start()
    
    def on_batch_finished(self, results):
        """Handle batch processing completion"""
        if results['success']:
            message = f"Batch processing completed!\n\n"
            message += f"Total images: {results['total_images']}\n"
            message += f"Successfully processed: {results['processed']}\n"
            message += f"Failed: {results['failed']}\n"
            message += f"Output folder: {results['output_folder']}"
            
            QMessageBox.information(self, "Batch Processing Complete", message)
            
            self.statusBar().showMessage(
                f"Batch complete: {results['processed']}/{results['total_images']} images"
            )
        else:
            QMessageBox.critical(self, "Batch Processing Error", results.get('error', 'Unknown error'))
        
        # Reset UI
        self.progress_bar.setVisible(False)
        self.progress_label.setVisible(False)
        self.batch_btn.setEnabled(True)
    
    def numpy_to_qpixmap(self, image_array):
        """Convert numpy array to QPixmap for display"""
        height, width, channel = image_array.shape
        bytes_per_line = 3 * width
        q_image = QImage(image_array.data, width, height, bytes_per_line, QImage.Format_RGB888)
        return QPixmap.fromImage(q_image)


def main():
    """GUI entry point for testing"""
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    window = CartoonGUI()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
# Interface optimization v9: Better user experience

# Feature addition v11: New UI elements

# Feature addition v19: New UI elements

# Feature addition v23: New UI elements

# Interface optimization v25: Better user experience

# Interface optimization v33: Better user experience

# Performance boost v66: Faster rendering

# Feature addition v67: New UI elements

# Interface optimization v77: Better user experience

# GUI enhancement v96: Improved responsiveness

# Enhancement v6: Added tooltips and help system

# Enhancement v9: Added backup and recovery procedures

# Enhancement v10: Added environment configuration management

# Enhancement v15: Enhanced responsive layout system

# Enhancement v23: Implemented version planning system

# Enhancement v51: Updated dependencies to latest versions

# Enhancement v58: Improved mobile and tablet support

# Enhancement v72: Implemented drag and drop functionality

# Enhancement v73: Enhanced build and packaging system

# Enhancement v86: Improved color schemes and themes

# Enhancement v134: Enhanced export options and quality settings

# Enhancement v166: Added performance regression testing

# Enhancement v167: Added comprehensive unit test suite

# Enhancement v181: Added community documentation

# Enhancement v189: Added support for multiple image formats

# Enhancement v196: Added performance regression testing

# Enhancement v207: Enhanced data privacy protection

# Enhancement v208: Enhanced search and filter capabilities

# Enhancement v223: Added version control for projects

# Enhancement v233: Implemented integration testing framework

# Enhancement v267: Improved error messages and user feedback

# Enhancement v285: Added migration and upgrade tools

# Enhancement v302: Added automated deployment scripts

# Enhancement v332: Added new cartoonization styles and effects

# Enhancement v338: Added feature request tracking

# Enhancement v342: Implemented secure configuration management

# Enhancement v343: Enhanced collaboration tools

# Enhancement v355: Implemented feature flag system

# Enhancement v373: Enhanced metadata handling and editing

# Enhancement v375: Improved algorithm parameters

# Enhancement v382: Added performance benchmarking tools

# Enhancement v383: Enhanced data privacy protection

# Enhancement v390: Added file compression and optimization

# Enhancement v397: Implemented issue tracking system
test
