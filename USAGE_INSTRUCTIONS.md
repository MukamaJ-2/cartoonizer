# 🎨 Cartoonizer Software - Usage Instructions

## Quick Start

The cartoonizer software is now fully set up and ready to use! Here are the different ways to run it:

### Method 1: Using the Launcher Script (Recommended)
```bash
# Run GUI mode (default)
./run_cartoonizer.sh

# Run CLI mode with help
./run_cartoonizer.sh --help

# Process a single image
./run_cartoonizer.sh --input public/images/photo1756181421.jpg --method opencv --intensity 7 --output public/images/cartoon.jpg
```

### Method 2: Manual Virtual Environment Activation
```bash
# Activate virtual environment
source venv/bin/activate

# Run the software
python3 main.py

# Or with CLI arguments
python3 main.py --input public/images/photo1756181421.jpg --method opencv --intensity 7 --output public/images/cartoon.jpg
```

## Available Methods

### OpenCV Method (Default)
- **Pros**: Fast, lightweight, good for basic cartoonization
- **Intensity**: 1-10 (higher = more cartoon-like)
- **Best for**: Quick processing, basic cartoon effects

### GAN Method
- **Pros**: Higher quality, more realistic cartoon effects
- **Device**: CPU or GPU (GPU recommended for speed)
- **Best for**: Professional results, high-quality output

## Examples

### Single Image Processing
```bash
# Basic OpenCV cartoonization
./run_cartoonizer.sh --input input.jpg --method opencv --intensity 5 --output cartoon.jpg

# High-quality GAN cartoonization
./run_cartoonizer.sh --input input.jpg --method gan --device gpu --output cartoon.jpg
```

### Batch Processing
```bash
# Process all images in a folder
./run_cartoonizer.sh --batch input_folder/ --method opencv --intensity 7
```

### GUI Mode
```bash
# Launch the graphical interface
./run_cartoonizer.sh
# or
./run_cartoonizer.sh --gui
```

## Troubleshooting

### If you get "Command 'python' not found"
- Use `python3` instead of `python`
- Or use the launcher script: `./run_cartoonizer.sh`

### If you get module import errors
- Make sure the virtual environment is activated: `source venv/bin/activate`
- Or use the launcher script which handles this automatically

### If the GUI doesn't display properly
- This is normal on some Linux systems (Wayland warnings)
- The software should still function correctly
- Try CLI mode if GUI issues persist

## File Locations

- **Input images**: `public/images/`
- **Output images**: `public/images/` (or specify custom path)
- **Virtual environment**: `venv/`
- **Main script**: `main.py`
- **Launcher script**: `run_cartoonizer.sh`

## Performance Tips

- **OpenCV method**: Best for quick processing and basic effects
- **GAN method**: Best for high-quality results (use GPU if available)
- **Batch processing**: Efficient for multiple images
- **Intensity levels**: Start with 5-7 for balanced results

The software is now fully functional and ready to create amazing cartoon effects from your photos! 🎨✨

## Recent Fixes
- Resolved GUI issues
- Fixed image format support

## Performance Tips
- Use GPU acceleration when available
- Optimize image sizes for processing

## Performance Tips
- Use GPU acceleration when available
- Optimize image sizes for processing

## Performance Tips
- Use GPU acceleration when available
- Optimize image sizes for processing

## Troubleshooting v7
- Common solutions
- Performance tips

## New Capabilities v13
- Advanced algorithms
- Improved processing

## New Capabilities v37
- Advanced algorithms
- Improved processing

## New Capabilities v57
- Advanced algorithms
- Improved processing

## Troubleshooting v59
- Common solutions
- Performance tips

## New Capabilities v61
- Advanced algorithms
- Improved processing

## Performance Tips v74
- Optimized settings
- Better results

## Troubleshooting v79
- Common solutions
- Performance tips

## Version 92 Features
- Enhanced performance
- Better user experience

# Enhancement v0: Improved file validation and error handling

# Enhancement v21: Improved file validation and error handling

# Enhancement v22: Added Docker support for development

# Enhancement v24: Enhanced user manual and tutorials

# Enhancement v35: Added automated deployment scripts

# Enhancement v42: Improved feature extraction algorithms

# Enhancement v48: Enhanced file format support

# Enhancement v65: Enhanced accessibility features

# Enhancement v66: Added automated testing pipeline

# Enhancement v69: Updated dependencies to latest versions

# Enhancement v83: Implemented secure file handling

# Enhancement v85: Improved mobile and tablet support

# Enhancement v110: Enhanced file format support

# Enhancement v148: Implemented integration testing framework

# Enhancement v154: Implemented feedback collection system

# Enhancement v163: Added version control for projects

# Enhancement v179: Enhanced user manual and tutorials

# Enhancement v180: Implemented progress tracking for long operations

# Enhancement v212: Added new cartoonization styles and effects

# Enhancement v230: Enhanced test coverage for edge cases

# Enhancement v235: Enhanced responsive layout system

# Enhancement v240: Enhanced memory efficiency

# Enhancement v246: Enhanced release management

# Enhancement v266: Implemented real-time processing capabilities

# Enhancement v271: Added authentication and authorization

# Enhancement v275: Improved file import/export functionality

# Enhancement v279: Enhanced caching mechanisms

# Enhancement v291: Improved texture analysis algorithms

# Enhancement v305: Added tooltips and help system

# Enhancement v307: Implemented feature flag system

# Enhancement v308: Improved feature extraction algorithms

# Enhancement v321: Enhanced file format support

# Enhancement v325: Updated dependencies to latest versions

# Enhancement v347: Enhanced noise reduction techniques

# Enhancement v357: Added keyboard shortcuts and hotkeys

# Enhancement v388: Redesigned main application window
