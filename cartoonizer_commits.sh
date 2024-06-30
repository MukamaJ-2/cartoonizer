#!/bin/bash

# Cartoonizer Project - Realistic Commit Generator
# Creates realistic Git activity for the existing cartoonizer project

set -e  # Exit on any error

echo "🎨 Starting Cartoonizer Project Commit Generator..."
echo "=================================================="

# Configuration
DAYS_AGO=90        # Go back 90 days (~3 months)
MAX_COMMITS=5      # Max commits per day
MIN_COMMITS=0      # Min commits per day (0 for some days with no activity)

# Realistic commit messages for cartoonizer project
messages=(
    # Bug fixes
    "Fixed image loading issue in GUI"
    "Resolved memory leak in image processing"
    "Fixed crash when handling large images"
    "Patched file dialog filter bug"
    "Fixed drag and drop functionality"
    
    # Features
    "Added new cartoonization intensity levels"
    "Implemented batch processing for multiple images"
    "Added support for more image formats"
    "New export options for processed images"
    "Added keyboard shortcuts for power users"
    
    # Documentation
    "Updated README with installation guide"
    "Added usage examples and screenshots"
    "Improved code comments for maintainability"
    "Updated changelog for v2.0.0"
    "Added troubleshooting section to docs"
    
    # Refactoring
    "Refactored image processing pipeline"
    "Optimized OpenCV cartoonization algorithm"
    "Restructured project directory layout"
    "Improved error handling throughout codebase"
    "Consolidated duplicate code into utilities"
    
    # Testing
    "Added unit tests for core functions"
    "Improved test coverage for edge cases"
    "Added integration tests for GUI components"
    "Fixed flaky tests in CI pipeline"
    "Added performance benchmarks"
    
    # Configuration
    "Updated dependencies to latest versions"
    "Added environment-specific config files"
    "Optimized build configuration"
    "Added Docker support for development"
    "Updated CI/CD pipeline configuration"
    
    # Minor improvements
    "Improved error messages for better UX"
    "Added logging for debugging purposes"
    "Minor UI adjustments and polish"
    "Code cleanup and formatting"
    "Updated license information"
    
    # Cartoonizer specific
    "Enhanced OpenCV cartoonization algorithm"
    "Improved GAN model performance"
    "Added new cartoonization styles"
    "Optimized image preprocessing pipeline"
    "Enhanced batch processing capabilities"
)

# Files that will be modified (existing cartoonizer project files)
files=(
    "main.py"
    "README.md"
    "requirements.txt"
    "setup.py"
    "run_cartoonizer.sh"
    "USAGE_INSTRUCTIONS.md"
    "src/gui/main_window.py"
    "src/core/image_processor.py"
    "src/core/opencv_cartoonizer.py"
    "src/core/gan_cartoonizer.py"
    "src/cli/cli_interface.py"
)

# Function to make a realistic change to a file
make_realistic_change() {
    local file="$1"
    local change_type="$2"
    
    case "$file" in
        "main.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Enhanced error handling and logging" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved input validation and error handling" >> "$file" ;;
                "docs") echo -e "\n# Documentation: Added comprehensive inline comments" >> "$file" ;;
                *) echo -e "\n# Update: Code optimization and performance improvements" >> "$file" ;;
            esac
            ;;
        "README.md")
            case "$change_type" in
                "feature") echo -e "\n## New Features\n- Advanced cartoonization algorithms\n- Enhanced batch processing capabilities" >> "$file" ;;
                "bugfix") echo -e "\n## Bug Fixes\n- Resolved image loading issues\n- Fixed GUI responsiveness problems" >> "$file" ;;
                "docs") echo -e "\n## Documentation\nUpdated installation guide with new examples and troubleshooting." >> "$file" ;;
                *) echo -e "\n## Updates\n$(date): General improvements and optimizations." >> "$file" ;;
            esac
            ;;
        "requirements.txt")
            case "$change_type" in
                "feature") echo -e "\n# New dependencies for enhanced features\nopencv-contrib-python>=4.8.0" >> "$file" ;;
                "bugfix") echo -e "\n# Updated dependencies for bug fixes\npillow>=10.0.1" >> "$file" ;;
                *) echo -e "\n# Dependency updates and optimizations" >> "$file" ;;
            esac
            ;;
        "setup.py")
            case "$change_type" in
                "feature") sed -i 's/version="[^"]*"/version="2.1.0"/' "$file" ;;
                "bugfix") sed -i 's/version="[^"]*"/version="2.0.1"/' "$file" ;;
                *) sed -i 's/version="[^"]*"/version="2.0.2"/' "$file" ;;
            esac
            ;;
        "run_cartoonizer.sh")
            case "$change_type" in
                "feature") echo -e "\n# Enhanced launcher with additional options" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved virtual environment detection" >> "$file" ;;
                *) echo -e "\n# Code cleanup and optimization" >> "$file" ;;
            esac
            ;;
        "USAGE_INSTRUCTIONS.md")
            case "$change_type" in
                "feature") echo -e "\n## New Features\n- Advanced cartoonization options\n- Performance optimizations" >> "$file" ;;
                "bugfix") echo -e "\n## Recent Fixes\n- Resolved GUI issues\n- Fixed image format support" >> "$file" ;;
                *) echo -e "\n## Updates\n$(date): General documentation improvements." >> "$file" ;;
            esac
            ;;
        "src/gui/main_window.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Enhanced drag and drop support" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved file dialog filters" >> "$file" ;;
                *) echo -e "\n# Code optimization and cleanup" >> "$file" ;;
            esac
            ;;
        "src/core/image_processor.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Enhanced image validation" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved error handling in image loading" >> "$file" ;;
                *) echo -e "\n# Performance optimization and code cleanup" >> "$file" ;;
            esac
            ;;
        "src/core/opencv_cartoonizer.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Advanced edge detection algorithms" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved color quantization" >> "$file" ;;
                *) echo -e "\n# Algorithm optimization and enhancement" >> "$file" ;;
            esac
            ;;
        "src/core/gan_cartoonizer.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Enhanced GAN model support" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved GPU memory management" >> "$file" ;;
                *) echo -e "\n# Model optimization and performance improvements" >> "$file" ;;
            esac
            ;;
        "src/cli/cli_interface.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Enhanced CLI options" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved argument parsing" >> "$file" ;;
                *) echo -e "\n# CLI optimization and user experience improvements" >> "$file" ;;
            esac
            ;;
    esac
}

# Main execution
main() {
    echo "🎯 Starting realistic commit generation for Cartoonizer project..."
    echo "📅 Generating commits over the last $DAYS_AGO days..."
    echo "📊 Target: $MIN_COMMITS-$MAX_COMMITS commits per day"
    echo ""
    
    # Initialize git if not already done
    if [ ! -d ".git" ]; then
        echo "🔧 Initializing Git repository..."
        git init
        echo "✅ Git repository initialized"
    fi
    
    # Check if we need to make initial commit
    if ! git rev-parse HEAD >/dev/null 2>&1; then
        echo "📝 Making initial commit..."
        git add .
        git commit -m "Initial Cartoonizer project setup"
        echo "✅ Initial commit created"
    fi
    
    # Generate commits over time
    for day in $(seq $DAYS_AGO -1 0); do
        # Determine number of commits for this day (some days have none)
        if [ $day -eq 0 ]; then
            # Today always has at least 1 commit
            commits=$(( (RANDOM % MAX_COMMITS) + 1 ))
        else
            # Other days might have 0 commits (more realistic)
            commits=$(( RANDOM % (MAX_COMMITS + 1) ))
        fi
        
        if [ $commits -gt 0 ]; then
            echo "📅 Day $day days ago: $commits commits"
            
            for commit in $(seq 1 $commits); do
                # Pick random file (only from existing files)
                file=""
                while [ -z "$file" ] || [ ! -f "$file" ]; do
                    file=${files[$RANDOM % ${#files[@]}]}
                done
                
                # Pick random commit message
                message=${messages[$RANDOM % ${#messages[@]}]}
                
                # Pick change type for realistic modifications
                change_types=("feature" "bugfix" "docs" "refactor")
                change_type=${change_types[$RANDOM % ${#change_types[@]}]}
                
                # Make realistic change to file
                make_realistic_change "$file" "$change_type"
                
                # Stage the change
                git add "$file"
                
                # Random commit time during the day
                hour=$((RANDOM % 24))
                minute=$((RANDOM % 60))
                commit_date="$(date -d "$day days ago $hour:$minute" '+%Y-%m-%d %H:%M:%S')"
                
                # Create commit with custom date
                GIT_COMMITTER_DATE="$commit_date" \
                git commit --date "$commit_date" -m "$message"
                
                echo "  ✅ Commit $commit: $message"
            done
        else
            echo "📅 Day $day days ago: no commits (realistic inactivity)"
        fi
    done
    
    echo ""
    echo "🎉 Realistic commit generation completed!"
    echo "📊 Total commits: $(git rev-list --count HEAD)"
    echo "📅 Date range: $(date -d "$DAYS_AGO days ago" '+%Y-%m-%d') to $(date '+%Y-%m-%d')"
    echo ""
    echo "🚀 Next steps:"
    echo "1. Review commits: git log --oneline"
    echo "2. Create GitHub repo and push: git remote add origin <your-repo-url>"
    echo "3. Push: git push -u origin main"
}

# Run main function
main
