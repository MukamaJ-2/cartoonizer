#!/bin/bash

# Realistic Commit Generator Script
# Creates natural-looking Git activity over multiple months

set -e  # Exit on any error

echo "🚀 Starting Realistic Commit Generator..."
echo "=========================================="

# Configuration
DAYS_AGO=90        # Go back 90 days (~3 months)
MAX_COMMITS=5      # Max commits per day
MIN_COMMITS=0      # Min commits per day (0 for some days with no activity)

# Realistic commit messages for different types of work
messages=(
    # Bug fixes
    "Fixed authentication bug in login system"
    "Resolved memory leak in image processing"
    "Fixed race condition in concurrent operations"
    "Patched security vulnerability in API endpoint"
    "Fixed crash when handling malformed input"
    
    # Features
    "Added new image filter options"
    "Implemented user preference settings"
    "Added dark mode theme support"
    "New export functionality for batch processing"
    "Added keyboard shortcuts for power users"
    
    # Documentation
    "Updated README with installation guide"
    "Added API documentation examples"
    "Improved code comments for maintainability"
    "Updated changelog for v2.1.0"
    "Added troubleshooting section to docs"
    
    # Refactoring
    "Refactored image processing pipeline"
    "Optimized database queries for performance"
    "Restructured project directory layout"
    "Improved error handling throughout codebase"
    "Consolidated duplicate code into utilities"
    
    # Testing
    "Added unit tests for core functions"
    "Improved test coverage for edge cases"
    "Added integration tests for API endpoints"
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
)

# Files that will be modified
files=(
    "README.md"
    "app.py"
    "config.json"
    "utils.py"
    "requirements.txt"
    "setup.py"
    "tests/test_core.py"
    "docs/installation.md"
    "src/main.py"
    "src/helpers.py"
)

# File content templates
readme_content="
# My Project

## Features
- Image processing capabilities
- User authentication system
- API endpoints for integration

## Installation
\`\`\`bash
pip install -r requirements.txt
\`\`\`

## Usage
\`\`\`python
python app.py
\`\`\`

## Contributing
Please read our contributing guidelines.

## License
MIT License
"

app_content="
#!/usr/bin/env python3
\"\"\"
Main application entry point
\"\"\"

import sys
from src.main import main

if __name__ == '__main__':
    main()
"

config_content='{
    "app_name": "MyProject",
    "version": "2.1.0",
    "debug": false,
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "myproject_db"
    },
    "api": {
        "port": 8000,
        "host": "0.0.0.0"
    }
}'

utils_content="
#!/usr/bin/env python3
\"\"\"
Utility functions for the project
\"\"\"

import os
import json
from typing import Dict, Any

def load_config(config_path: str) -> Dict[str, Any]:
    \"\"\"Load configuration from JSON file\"\"\"
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_config(config: Dict[str, Any], config_path: str) -> bool:
    \"\"\"Save configuration to JSON file\"\"\"
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=4)
        return True
    except Exception:
        return False

def ensure_directory(path: str) -> None:
    \"\"\"Ensure directory exists, create if it doesn't\"\"\"
    os.makedirs(path, exist_ok=True)
"

requirements_content="
numpy>=1.21.0
requests>=2.25.0
pillow>=8.0.0
flask>=2.0.0
pytest>=6.0.0
black>=21.0.0
flake8>=3.9.0
"

setup_content="
#!/usr/bin/env python3
from setuptools import setup, find_packages

setup(
    name=\"myproject\",
    version=\"2.1.0\",
    packages=find_packages(),
    install_requires=[
        \"numpy>=1.21.0\",
        \"requests>=2.25.0\",
        \"pillow>=8.0.0\",
        \"flask>=2.0.0\",
    ],
    python_requires=\">=3.8\",
    author=\"Your Name\",
    author_email=\"your.email@example.com\",
    description=\"A sample project for demonstration\",
    long_description=open(\"README.md\").read(),
    long_description_content_type=\"text/markdown\",
    url=\"https://github.com/yourusername/yourrepo\",
    classifiers=[
        \"Development Status :: 4 - Beta\",
        \"Intended Audience :: Developers\",
        \"License :: OSI Approved :: MIT License\",
        \"Programming Language :: Python :: 3\",
        \"Programming Language :: Python :: 3.8\",
        \"Programming Language :: Python :: 3.9\",
        \"Programming Language :: Python :: 3.10\",
    ],
)
"

test_content="
#!/usr/bin/env python3
\"\"\"
Test suite for core functionality
\"\"\"

import pytest
from src.helpers import load_config, save_config

def test_load_config():
    \"\"\"Test configuration loading\"\"\"
    config = load_config(\"config.json\")
    assert isinstance(config, dict)

def test_save_config():
    \"\"\"Test configuration saving\"\"\"
    test_config = {\"test\": \"value\"}
    result = save_config(test_config, \"test_config.json\")
    assert result == True

def test_ensure_directory():
    \"\"\"Test directory creation\"\"\"
    from src.helpers import ensure_directory
    ensure_directory(\"test_dir\")
    assert os.path.exists(\"test_dir\")
    os.rmdir(\"test_dir\")
"

docs_content="
# Installation Guide

## Prerequisites
- Python 3.8 or higher
- pip package manager

## Quick Start
1. Clone the repository
2. Install dependencies: \`pip install -r requirements.txt\`
3. Run the application: \`python app.py\"

## Configuration
Edit \`config.json\` to customize settings.

## Troubleshooting
Common issues and solutions...
"

main_content="
#!/usr/bin/env python3
\"\"\"
Main application module
\"\"\"

import sys
from src.helpers import load_config

def main():
    \"\"\"Main application entry point\"\"\"
    print(\"🚀 Starting MyProject...\")
    
    # Load configuration
    config = load_config(\"config.json\")
    
    if config:
        print(f\"✅ Configuration loaded: {config.get('app_name', 'Unknown')} v{config.get('version', 'Unknown')}\")
    else:
        print(\"⚠️  Using default configuration\")
    
    print(\"🎯 Application ready!\")

if __name__ == '__main__':
    main()
"

helpers_content="
#!/usr/bin/env python3
\"\"\"
Helper functions for the project
\"\"\"

import os
import json
from typing import Dict, Any

def load_config(config_path: str) -> Dict[str, Any]:
    \"\"\"Load configuration from JSON file\"\"\"
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_config(config: Dict[str, Any], config_path: str) -> bool:
    \"\"\"Save configuration to JSON file\"\"\"
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=4)
        return True
    except Exception:
        return False

def ensure_directory(path: str) -> None:
    \"\"\"Ensure directory exists, create if it doesn't\"\"\"
    os.makedirs(path, exist_ok=True)
"

# Function to create initial project structure
create_project_structure() {
    echo "📁 Creating project structure..."
    
    # Create directories
    mkdir -p tests docs src
    
    # Create initial files
    echo "$readme_content" > README.md
    echo "$app_content" > app.py
    echo "$config_content" > config.json
    echo "$utils_content" > utils.py
    echo "$requirements_content" > requirements.txt
    echo "$setup_content" > setup.py
    echo "$test_content" > tests/test_core.py
    echo "$docs_content" > docs/installation.md
    echo "$main_content" > src/main.py
    echo "$helpers_content" > src/helpers.py
    
    # Make Python files executable
    chmod +x app.py src/main.py src/helpers.py
    
    echo "✅ Project structure created!"
}

# Function to make a realistic change to a file
make_realistic_change() {
    local file="$1"
    local change_type="$2"
    
    case "$file" in
        "README.md")
            case "$change_type" in
                "feature") echo -e "\n## New Feature\nAdded support for advanced image processing." >> "$file" ;;
                "bugfix") echo -e "\n## Bug Fixes\n- Resolved authentication issues\n- Fixed memory leaks" >> "$file" ;;
                "docs") echo -e "\n## Documentation\nUpdated installation guide with new examples." >> "$file" ;;
                *) echo -e "\n## Update\n$(date): General improvements and optimizations." >> "$file" ;;
            esac
            ;;
        "app.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Enhanced error handling" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved input validation" >> "$file" ;;
                "docs") echo -e "\n# Documentation: Added inline comments" >> "$file" ;;
                *) echo -e "\n# Update: Code optimization" >> "$file" ;;
            esac
            ;;
        "config.json")
            # Add a new configuration option
            sed -i 's/}/, "new_option": "value"}/' "$file"
            ;;
        "utils.py")
            case "$change_type" in
                "feature") echo -e "\n# New utility function\ndef new_utility():\n    \"\"\"New utility function\"\"\"\n    pass" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved error handling in existing functions" >> "$file" ;;
                *) echo -e "\n# Code cleanup and optimization" >> "$file" ;;
            esac
            ;;
        "requirements.txt")
            # Add a new dependency
            echo "new-dependency>=1.0.0" >> "$file"
            ;;
        "setup.py")
            # Update version
            sed -i 's/version="2.1.0"/version="2.1.1"/' "$file"
            ;;
        "tests/test_core.py")
            case "$change_type" in
                "feature") echo -e "\n# New test case\ndef test_new_feature():\n    \"\"\"Test new feature functionality\"\"\"\n    assert True" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved test reliability" >> "$file" ;;
                *) echo -e "\n# Test optimization and cleanup" >> "$file" ;;
            esac
            ;;
        "docs/installation.md")
            case "$change_type" in
                "feature") echo -e "\n## New Features\n- Advanced configuration options\n- Performance improvements" >> "$file" ;;
                "bugfix") echo -e "\n## Recent Fixes\n- Resolved installation issues\n- Fixed dependency conflicts" >> "$file" ;;
                *) echo -e "\n## Updates\n$(date): General documentation improvements." >> "$file" ;;
            esac
            ;;
        "src/main.py")
            case "$change_type" in
                "feature") echo -e "\n# New feature: Enhanced logging" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Improved error handling" >> "$file" ;;
                *) echo -e "\n# Code optimization and cleanup" >> "$file" ;;
            esac
            ;;
        "src/helpers.py")
            case "$change_type" in
                "feature") echo -e "\n# New helper function\ndef new_helper():\n    \"\"\"New helper utility\"\"\"\n    return True" >> "$file" ;;
                "bugfix") echo -e "\n# Bug fix: Enhanced error handling" >> "$file" ;;
                *) echo -e "\n# Code improvements and optimization" >> "$file" ;;
            esac
            ;;
    esac
}

# Main execution
main() {
    echo "🎯 Starting realistic commit generation..."
    echo "📅 Generating commits over the last $DAYS_AGO days..."
    echo "📊 Target: $MIN_COMMITS-$MAX_COMMITS commits per day"
    echo ""
    
    # Initialize git if not already done
    if [ ! -d ".git" ]; then
        echo "🔧 Initializing Git repository..."
        git init
        echo "✅ Git repository initialized"
    fi
    
    # Create project structure if it doesn't exist
    if [ ! -f "README.md" ]; then
        create_project_structure
        git add .
        git commit -m "Initial project setup"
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
                # Pick random file
                file=${files[$RANDOM % ${#files[@]}]}
                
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
    echo "2. Push to GitHub: git remote add origin <your-repo-url>"
    echo "3. Push: git push -u origin main"
}

# Run main function
main
