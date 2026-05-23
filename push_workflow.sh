#!/bin/bash

# Navigate to your repo directory
cd ~/path/to/agate-core-build

# Pull latest changes
git pull origin main

# Update the workflow file with the cache-clearing version
cat > .github/workflows/main.yml << 'EOF'
name: Build Android APK

on:
  push:
    branches: [ main ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-22.04
    
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      
      - name: Clean previous builds
        run: rm -rf .buildozer/ bin/

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
          
      - name: Setup Java
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Install System Dependencies
        run: |
          sudo apt-get update
          sudo apt-get install -y \
            git zip unzip \
            autoconf libtool pkg-config \
            zlib1g-dev libncurses5-dev libncursesw5-dev \
            libtinfo5 cmake libffi-dev libssl-dev
            
      - name: Install Python Dependencies
        run: |
          pip install --upgrade pip
          pip install buildozer cython virtualenv

      - name: Build with Buildozer
        # 'yes |' handles any unaccepted license prompts automatically
        run: yes | buildozer android debug

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: android-apk
          path: bin/*.apk

      - name: Upload Logs on Failure
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: buildozer-logs
          path: .buildozer/
EOF

# Stage the changes
git add .github/workflows/main.yml

# Commit the changes
git commit -m "Fix: Add cache cleanup to buildozer workflow"

# Push to main
git push origin main

echo "✅ Workflow updated and pushed!"
