#!/usr/bin/env bash
# Cross-platform venv creation and dependency install for TaskForge
set -e
python -m venv .venv

if [ -f ".venv/bin/activate" ]; then
    echo "Activating venv for Unix-style shells..."
    source .venv/bin/activate
else
    echo "Created virtual environment in .venv. To activate on Windows PowerShell use: .\\.venv\\Scripts\\Activate.ps1"
fi

pip install --upgrade pip
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
fi

echo "Setup complete. Activate the venv and run examples or run_tests.sh to validate the tutorial snippets."
