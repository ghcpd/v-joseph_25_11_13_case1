#!/usr/bin/env bash
set -e
if [ -f ".venv/Scripts/python.exe" ]; then
    .venv/Scripts/python.exe run_examples.py
else
    .venv/bin/python run_examples.py
fi
