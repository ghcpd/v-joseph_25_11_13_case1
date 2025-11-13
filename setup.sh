#!/usr/bin/env bash
set -e
python -m venv .venv
if [ -f ".venv/Scripts/python.exe" ]; then
    .venv/Scripts/python.exe -m pip install --upgrade pip
    .venv/Scripts/python.exe -m pip install -e .
else
    .venv/bin/python -m pip install --upgrade pip
    .venv/bin/python -m pip install -e .
fi

echo "Setup complete. To activate the venv:"
echo "  POSIX: source .venv/bin/activate"
echo "  PowerShell: .\\.venv\\Scripts\\Activate.ps1"