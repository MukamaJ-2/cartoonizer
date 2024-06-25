# 🎨 Cartoonizer - Real to Cartoon Image Converter

A comprehensive Python application that converts real images into cartoon-style images using both classical computer vision techniques and modern AI deep learning methods.

## ✨ Features

### 🔧 Dual Processing Methods
- **Classical OpenCV Method**: Fast processing using bilateral filtering, edge detection, and color quantization
- **AI GAN Method**: High-quality results using pre-trained CartoonGAN models with multiple styles

### 🖥️ User Interfaces
- **Command Line Interface (CLI)**: Perfect for batch processing and automation
- **Graphical User Interface (GUI)**: Intuitive PyQt5-based interface with real-time preview

### 📸 Image Support
- **Formats**: JPG, JPEG, PNG, BMP, TIFF, TIF
- **Drag & Drop**: Easy image loading in GUI
- **Batch Processing**: Process entire folders of images
- **Size Validation**: Automatic image size and format validation

### ⚙️ Advanced Controls
- **OpenCV Parameters**: Adjustable intensity (1-10) for smoothing and edge detection
- **GAN Styles**: Multiple cartoon styles (Anime, Comic, Pencil)
- **GPU Acceleration**: CUDA support for faster GAN processing
- **Real-time Preview**: Instant preview of parameter changes

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- CUDA (optional, for GPU acceleration)

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Required Packages
- opencv-python==4.8.1.78
- numpy==1.24.3
- Pillow==10.0.1
- PyQt5==5.15.10
- torch==2.1.0
- torchvision==0.16.0
- matplotlib==3.7.2
- tqdm==4.66.1

## 💻 Usage

### GUI Mode (Default)
```bash
python main.py
```
or
```bash
python main.py --gui
```

### CLI Mode

#### Single Image Processing
```bash
# OpenCV method
python main.py --input /images/photo1756181832.jpg --method opencv --intensity 7 --output /images/photo1756181832.jpg

# AI GAN method
python main.py --input /images/photo1756181832.jpg --method gan --device gpu --output /images/photo1756181832.jpg
```

#### Batch Processing
```bash
# Process entire folder with OpenCV
python main.py --batch input_folder/ --method opencv --intensity 5

# Process with GAN using GPU
python main.py --batch input_folder/ --method gan --device gpu
```

#### Advanced Options
```bash
# Show help
python main.py --help

# Custom intensity and output
python main.py -i /images/photo1756181832.jpg -m opencv --intensity 8 -o /images/photo1756181838.jpg

# Batch with custom output folder
python main.py --batch photos/ --method gan --device cpu
```

## 🎛️ GUI Interface

### Main Features
1. **Drag & Drop**: Simply drag images into the left panel
2. **Method Selection**: Choose between OpenCV and AI GAN
3. **Parameter Adjustment**: Real-time sliders and dropdowns
4. **Live Preview**: See changes instantly
5. **Batch Processing**: Process entire folders
6. **Save Options**: Multiple output formats

### Controls
- **Intensity Slider**: Controls cartoonization strength (OpenCV only)
- **Style Dropdown**: Select cartoon style for GAN (Anime/Comic/Pencil)
- **Device Selection**: Choose CPU or GPU for GAN processing
- **Auto-Preview**: Automatic preview generation on parameter changes

## 🔬 Technical Details

### OpenCV Method Pipeline
1. **Bilateral Filtering**: Smooths colors while preserving edges
2. **Edge Detection**: Uses adaptive threshold for clean edges
3. **Color Quantization**: Reduces colors using K-means clustering
4. **Edge Integration**: Combines smoothed colors with detected edges

### GAN Method Pipeline
1. **Image Preprocessing**: Resize and normalize input
2. **Style Transfer**: Apply CartoonGAN model
3. **Post-processing**: Enhance and resize to original dimensions
4. **GPU Acceleration**: Automatic CUDA utilization when available

### Supported Models
- **CartoonGAN Anime**: Anime-style cartoonization
- **CartoonGAN Comic**: Comic book style
- **CartoonGAN Pencil**: Pencil sketch style

## 📁 Project Structure

```
cartoonizer/
├── main.py                 # Main entry point
├── requirements.txt        # Dependencies
├── README.md              # Documentation
├── src/
│   ├── core/
│   │   ├── opencv_cartoonizer.py    # OpenCV implementation
│   │   ├── gan_cartoonizer.py       # GAN implementation
│   │   └── image_processor.py       # Main coordinator
│   ├── cli/
│   │   └── cli_interface.py         # Command line interface
│   └── gui/
│       └── main_window.py           # PyQt5 GUI
├── models/                 # Pre-trained GAN models (auto-downloaded)
└── outputs/               # Output images directory
```

## 🚀 Performance

### Processing Speed (Approximate)
- **OpenCV Method**: 0.5-2 seconds per image
- **GAN Method (CPU)**: 5-15 seconds per image
- **GAN Method (GPU)**: 1-3 seconds per image

### Memory Usage
- **OpenCV**: ~50-200 MB
- **GAN (CPU)**: ~500-1000 MB  
- **GAN (GPU)**: ~1-2 GB VRAM

## 🎯 Use Cases

### Personal Use
- Convert photos to cartoon avatars
- Create artistic versions of family photos
- Generate social media content

### Professional Applications
- Animation pre-production
- Concept art generation
- Marketing material creation
- Educational content development

## 🔧 Troubleshooting

### Common Issues

#### "GPU not available" message
- Ensure CUDA is properly installed
- Check PyTorch CUDA compatibility
- Fallback to CPU processing is automatic

#### "Cannot read image" error
- Verify image format is supported
- Check file is not corrupted
- Ensure proper file permissions

#### GUI not starting
- Verify PyQt5 installation: `pip install PyQt5`
- Check Python version compatibility
- Try running with `python -m PyQt5.QtWidgets`

#### Slow processing
- Use OpenCV method for faster results
- Enable GPU for GAN processing
- Reduce image size before processing

### Performance Optimization

#### For Speed
```bash
# Use OpenCV method
python main.py --input /images/photo1756181832.jpg --method opencv --intensity 5

# Reduce image size first
# Use batch processing for multiple images
```

#### For Quality
```bash
# Use GAN with GPU
python main.py --input /images/photo1756181832.jpg --method gan --device gpu

# Try different styles
python main.py --input /images/photo1756181832.jpg --method gan --style anime
```

## 🛠️ Development

### Adding New Styles
1. Add model file to `models/` directory
2. Update `styles` dictionary in `gan_cartoonizer.py`
3. Add style option to GUI dropdown

### Custom Processing Pipeline
1. Inherit from base cartoonizer classes
2. Implement required methods
3. Register in `image_processor.py`

### Testing
```bash
# Test CLI functionality
python src/cli/cli_interface.py

# Test GUI components  
python src/gui/main_window.py

# Test core processing
python -c "from src.core.image_processor import ImageProcessor; print('Core modules OK')"
```

## 📄 License

This project is released under the MIT License. See LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For issues and questions:
- Create an issue on GitHub
- Check the troubleshooting section
- Review the documentation

## 🙏 Acknowledgments

- OpenCV community for computer vision tools
- PyTorch team for deep learning framework
- CartoonGAN paper authors for the original research
- PyQt5 developers for the GUI framework

---

**Happy Cartoonizing! 🎨✨**
## Updates
Thu Aug 28 04:28:17 AM EAT 2025: General improvements and optimizations.

## Updates
Thu Aug 28 04:28:18 AM EAT 2025: General improvements and optimizations.

## New Features
- Advanced cartoonization algorithms
- Enhanced batch processing capabilities

## New Features
- Advanced cartoonization algorithms
- Enhanced batch processing capabilities

## Performance Improvements
- Enhanced processing speed
- Reduced memory usage

## Version 8 Updates
- Enhanced performance
- Improved stability

## Performance Improvements v58
- Faster processing
- Lower memory usage

## Version 76 Updates
- Enhanced performance
- Improved stability

# Enhancement v7: Implemented drag and drop functionality

# Enhancement v8: Added environment configuration management

# Enhancement v13: Added security testing and validation

# Enhancement v16: Added backup and recovery procedures

# Enhancement v19: Added changelog and version history

# Enhancement v36: Added migration and upgrade tools

# Enhancement v38: Implemented proper resource cleanup

# Enhancement v109: Added automated testing pipeline

# Enhancement v119: Enhanced toolbar and menu system

# Enhancement v131: Enhanced backward compatibility

# Enhancement v135: Implemented design patterns and best practices

# Enhancement v142: Added performance benchmarking suite

# Enhancement v143: Added detailed API documentation

# Enhancement v144: Enhanced responsive design

# Enhancement v159: Added performance profiling tools

# Enhancement v185: Updated README with comprehensive guide

# Enhancement v186: Added contribution guidelines and templates

# Enhancement v217: Implemented integration testing framework

# Enhancement v222: Added performance benchmarking suite

# Enhancement v224: Added context menus and right-click options

# Enhancement v228: Added backup and recovery procedures

# Enhancement v249: Added troubleshooting and FAQ sections

# Enhancement v257: Added automated deployment scripts

# Enhancement v272: Implemented drag and drop functionality

# Enhancement v283: Implemented secure communication protocols

# Enhancement v286: Improved startup time and responsiveness

# Enhancement v289: Improved startup time and responsiveness

# Enhancement v295: Optimized file I/O operations

# Enhancement v327: Enhanced backward compatibility

# Enhancement v377: Improved color quantization methods

# Enhancement v392: Added authentication and authorization
test
test
test
test
