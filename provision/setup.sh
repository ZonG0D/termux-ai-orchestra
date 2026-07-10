#!/bin/bash

# Termux AI Orchestra - Provisioning Script
# Set up a environment optimized for AI Agents

set -e

echo "🚀 Starting provisioning for termux-ai-orchestra environment..."

# 1. Update system
pkg update -y && pkg upgrade -y

# 2. Install essential CLI tools for agents
packages=(
    python
    git
    curl
    wget
    termux-api
    nodejs
    ffmpeg
)

echo "📦 Installing packages: ${packages[*]}..."
for pkg in "${packages[@]}"; do
    pkg install "$pkg" -y || echo "Warning: Failed to install $pkg, moving on..."
done

# 3. Setup Python Virtual Environment for the Core
if [ -d "~/termux-ai-orchestra/core/venv" ]; then
    echo "♻️  Cleaning existing venv..."
    rm -rf ~/termux-ai-orchestra/core/venv
fi

cd ~/termux-ai-orchestra/core
python -m venv venv
source venv/bin/activate

# 4. Install Core Dependencies (Placeholder)
pip install --upgrade pip
touch requirements.txt

echo "✅ Provisioning Complete!"
echo "👉 To start using the core, run: cd ~/termux-ai-orchestra/core && source venv/bin/activate"