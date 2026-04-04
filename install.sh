#!/data/data/com.termux/files/usr/bin/bash

# ═══════════════════════════════════════
# Minecraft Analyzer Installer
# Created by adem1545
# ═══════════════════════════════════════

clear
echo "⛏ Installing Minecraft Analyzer..."
echo "🛠 Created by adem1545"
echo ""

# Update and upgrade packages
pkg update -y && pkg upgrade -y

# Install required packages
pkg install -y git python

# Install required packages py3
pkg install -y git python3

# Clone the project from GitHub
echo "📥 Cloning the GitHub repository..."
git clone https://github.com/ademlo1545bobby/minecraft_analyzer.git

# Change into the project directory
cd minecraft-analyzer || exit

# Make the main script executable
chmod +x minecraft_analyzer_v4.py

echo ""
echo "✅ Installation complete!"
echo "🚀 To start the program, run:"
echo "cd minecraft-analyzer"
echo "python minecraft_analyzer_v4.py"