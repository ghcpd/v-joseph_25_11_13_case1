#!/usr/bin/env bash
set -euo pipefail

if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi

source .venv/bin/activate

python3 -m pip install --upgrade pip
python3 -m pip install -e .
python3 -m pip install -r requirements.txt
