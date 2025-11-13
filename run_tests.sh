#!/usr/bin/env bash
set -e

# Run the example scripts using the venv python if present
if [ -f ".venv/Scripts/python.exe" ]; then
    PYTHON=.venv/Scripts/python.exe
elif [ -f ".venv/bin/python" ]; then
    PYTHON=.venv/bin/python
else
    PYTHON=python
fi

echo "Running example scripts with: $PYTHON"
$PYTHON -c "import sys, os; sys.path.insert(0, os.getcwd()); import examples.quickstart"
$PYTHON -c "import sys, os; sys.path.insert(0, os.getcwd()); import examples.periodic"
$PYTHON -c "import sys, os; sys.path.insert(0, os.getcwd()); import examples.conditional_stop"

echo "All example scripts ran successfully"
