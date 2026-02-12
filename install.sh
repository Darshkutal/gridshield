#!/bin/bash

# GridShield AI - Installation & Setup Script
# SkillsUSA Competition Project

echo "================================================================================"
echo "                    GridShield AI - Installation Script"
echo "                   Richland High School, Prosper, TX"
echo "================================================================================"
echo ""

# Check Python version
echo "🔍 Checking Python installation..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

echo "✅ Python 3 detected"
echo ""

# Ask user which version to set up
echo "Which version would you like to set up?"
echo ""
echo "1. Terminal Demo (Recommended for competition)"
echo "   - Works anywhere, no camera/display needed"
echo "   - Minimal dependencies"
echo "   - Perfect for presentations"
echo ""
echo "2. Full GUI Version"
echo "   - Requires display and camera"
echo "   - Full visual interface"
echo "   - More dependencies"
echo ""
echo "3. Both versions"
echo ""
read -p "Enter choice (1, 2, or 3): " choice

case $choice in
    1)
        echo ""
        echo "📦 Installing dependencies for Terminal Demo..."
        pip3 install numpy
        echo ""
        echo "✅ Terminal Demo ready!"
        echo ""
        echo "To run: python3 gridshield_demo.py"
        ;;
    2)
        echo ""
        echo "📦 Installing dependencies for GUI Version..."
        pip3 install opencv-python numpy pygame ultralytics
        echo ""
        echo "✅ GUI Version ready!"
        echo ""
        echo "To run: python3 gridshield_ai.py"
        ;;
    3)
        echo ""
        echo "📦 Installing all dependencies..."
        pip3 install opencv-python numpy pygame ultralytics
        echo ""
        echo "✅ Both versions ready!"
        echo ""
        echo "Terminal Demo: python3 gridshield_demo.py"
        echo "GUI Version:   python3 gridshield_ai.py"
        ;;
    *)
        echo "Invalid choice. Exiting."
        exit 1
        ;;
esac

echo ""
echo "================================================================================"
echo "                         Installation Complete! 🎉"
echo "================================================================================"
echo ""
echo "📖 Quick Start:"
echo "   • Read README.md for full documentation"
echo "   • Terminal demo works on any system"
echo "   • GUI version requires display/camera"
echo ""
echo "🎯 For SkillsUSA Judges:"
echo "   Just run: python3 gridshield_demo.py"
echo ""
echo "================================================================================"
