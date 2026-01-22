#!/bin/bash

echo "Starting Student Learning Efficiency Calculator..."
echo ""

if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Running setup..."
    ./setup.sh
fi

source venv/bin/activate

streamlit run app.py