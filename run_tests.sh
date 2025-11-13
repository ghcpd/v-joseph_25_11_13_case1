#!/usr/bin/env bash
set -euo pipefail

if [ ! -f ".venv/bin/activate" ]; then
    echo "Please run ./setup.sh before running tests."
    exit 1
fi

source .venv/bin/activate

python3 -m tests.readme_examples
