#!/bin/bash

# Quick Demo Script - Shows how realistic commits work
# This creates a small example with just 7 days of activity

echo "🎬 Realistic Commits Demo - 7 Days of Activity"
echo "================================================"

# Create demo directory
mkdir -p demo-project
cd demo-project

# Initialize git
git init

# Create a simple project
echo "# Demo Project" > README.md
echo "print('Hello World')" > app.py
echo "{}" > config.json

# Initial commit
git add .
git commit -m "Initial project setup"

echo "📅 Day 6: 2 commits"
echo "Added new feature" >> README.md
git add README.md
GIT_COMMITTER_DATE="2024-08-21 10:30:00" git commit --date "2024-08-21 10:30:00" -m "Added new feature to README"

echo "Fixed bug in app" >> app.py
git add app.py
GIT_COMMITTER_DATE="2024-08-21 15:45:00" git commit --date "2024-08-21 15:45:00" -m "Fixed bug in main application"

echo "📅 Day 5: no commits (realistic inactivity)"

echo "📅 Day 4: 1 commit"
echo '"debug": true' >> config.json
git add config.json
GIT_COMMITTER_DATE="2024-08-23 09:15:00" git commit --date "2024-08-23 09:15:00" -m "Added debug configuration option"

echo "📅 Day 3: 3 commits"
echo "## Installation" >> README.md
git add README.md
GIT_COMMITTER_DATE="2024-08-24 11:20:00" git commit --date "2024-08-24 11:20:00" -m "Added installation instructions"

echo "# Enhanced error handling" >> app.py
git add app.py
GIT_COMMITTER_DATE="2024-08-24 14:30:00" git commit --date "2024-08-24 14:30:00" -m "Enhanced error handling in application"

echo "## Usage Examples" >> README.md
git add README.md
GIT_COMMITTER_DATE="2024-08-24 16:45:00" git commit --date "2024-08-24 16:45:00" -m "Added usage examples to documentation"

echo "📅 Day 2: no commits (weekend break)"

echo "📅 Day 1: 1 commit"
echo '"version": "1.1.0"' >> config.json
git add config.json
GIT_COMMITTER_DATE="2024-08-26 13:00:00" git commit --date "2024-08-26 13:00:00" -m "Updated version to 1.1.0"

echo "📅 Day 0 (today): 2 commits"
echo "## Contributing" >> README.md
git add README.md
GIT_COMMITTER_DATE="$(date '+%Y-%m-%d 10:00:00')" git commit --date "$(date '+%Y-%m-%d 10:00:00')" -m "Added contributing guidelines"

echo "# Performance optimization" >> app.py
git add app.py
GIT_COMMITTER_DATE="$(date '+%Y-%m-%d 15:30:00')" git commit --date "$(date '+%Y-%m-%d 15:30:00')" -m "Performance optimization for main loop"

echo ""
echo "🎉 Demo completed!"
echo "📊 Total commits: $(git rev-list --count HEAD)"
echo ""
echo "📋 View your commits:"
echo "git log --oneline"
echo ""
echo "📊 View commit graph:"
echo "git log --graph --oneline --all"
echo ""
echo "🚀 This shows how the full script works over 90 days!"
echo "Run './realistic_commits.sh' for the full experience."
