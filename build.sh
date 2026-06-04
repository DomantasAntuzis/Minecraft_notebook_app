#!/bin/bash

# Build script for Minecraft Notepad
# Usage: ./build.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "🔧 Building Minecraft Notepad..."

# Install dependencies if needed
if ! pip list 2>/dev/null | grep -q "PyQt6"; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Create icon if it doesn't exist
if [ ! -f "assets/app_icon.ico" ]; then
    echo "🎨 Creating default icon..."
    # Create a simple placeholder icon (you can replace this with a real icon)
    python3 << 'EOF'
from PIL import Image, ImageDraw, ImageFont
import os

# Create a 64x64 icon
icon = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
draw = ImageDraw.Draw(icon)

# Draw a simple book outline
draw.rectangle([4, 2, 60, 60], fill=(100, 100, 100, 255))
draw.rectangle([12, 10, 52, 50], fill=(50, 50, 50, 255))
icon.save('assets/app_icon.ico', 'ICO')
print("✅ Icon created!")
EOF
fi

# Build with PyInstaller
echo "📦 Building executable..."
# On Linux, --add-data needs format: --add-data=SOURCE:DEST (no spaces)
pyinstaller --clean --noconfirm --onefile \
    --name "MinecraftNotepad" \
    --windowed \
    --add-data=assets:assets \
    main.py

echo "✅ Build complete!"
echo "📁 The executable is at: dist/MinecraftNotepad"
