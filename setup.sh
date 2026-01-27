#!/usr/bin/env bash
# Setup script for TaskForge development environment
# Works on Unix/Linux/macOS

set -e  # Exit on error

echo "=========================================="
echo "TaskForge Setup"
echo "=========================================="

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install the package in development mode
echo "Installing TaskForge in development mode..."
pip install -e .

echo ""
echo "=========================================="
echo "✓ Setup complete!"
echo "=========================================="
echo ""
echo "To activate the virtual environment, run:"
echo "  source .venv/bin/activate"
echo ""
