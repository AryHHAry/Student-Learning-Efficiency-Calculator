#!/bin/bash

# Setup script for Student Learning Efficiency Calculator
# Author: Ary HH (aryhharyanto@proton.me)

echo "========================================="
echo "Student Learning Efficiency Calculator"
echo "Setup Script"
echo "========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
required_version="3.11"

if (( $(echo "$python_version < $required_version" | bc -l) )); then
    echo "Error: Python 3.11 or higher required. Found: $python_version"
    echo "Python 3.13 is not yet fully supported. Please use Python 3.11 or 3.12"
    exit 1
fi

if (( $(echo "$python_version >= 3.13" | bc -l) )); then
    echo "Warning: Python 3.13 detected. Some dependencies may not work correctly."
    echo "Recommended: Python 3.11 or 3.12"
fi

echo "✓ Python $python_version detected"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists"
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "✓ pip upgraded"
echo ""

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create .env file if not exists
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created - please update with your values"
else
    echo ".env file already exists"
fi
echo ""

# Create necessary directories
echo "Creating directories..."
mkdir -p logs
mkdir -p .streamlit
echo "✓ Directories created"
echo ""

echo "========================================="
echo "Setup complete!"
echo "========================================="
echo ""
echo "To run the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run: streamlit run app.py"
echo ""
echo "Or simply run: ./run.sh"
echo ""