#!/usr/bin/env bash
# Test script for TaskForge tutorial examples
# Runs all corrected examples from corrected_readme.md

set -e  # Exit on error

# Activate virtual environment if not already active
if [ -z "$VIRTUAL_ENV" ]; then
    if [ -f ".venv/bin/activate" ]; then
        source .venv/bin/activate
    else
        echo "Error: Virtual environment not found. Run setup.sh first."
        exit 1
    fi
fi

echo "=========================================="
echo "TaskForge Tutorial Test Suite"
echo "=========================================="
echo ""

# Create temporary test directory
TEST_DIR=$(mktemp -d)
trap "rm -rf $TEST_DIR" EXIT

echo "Test Directory: $TEST_DIR"
echo ""

# Test 1: Quick Start Example
echo "=========================================="
echo "Test 1: Quick Start Example"
echo "=========================================="

cat > "$TEST_DIR/test_quickstart.py" << 'EOF'
import asyncio
from datetime import datetime
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def say_hello(name, emoji="👋"):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

# Add a delayed job (2 second delay)
scheduler.schedule(delay=2, func=say_hello, name="Alice")

# Run all scheduled tasks
asyncio.run(scheduler.run(show_summary=True))

print("✓ PASS: Quick Start Example")
EOF

python "$TEST_DIR/test_quickstart.py"
echo ""

# Test 2: Periodic Jobs
echo "=========================================="
echo "Test 2: Periodic Jobs Example"
echo "=========================================="

cat > "$TEST_DIR/test_periodic.py" << 'EOF'
import asyncio
import time
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler("periodic")

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

# Run a task every 3 seconds, execute 2 times total
asyncio.run(scheduler.run_periodic(interval=3, func=greet, stop_after=2))

print("✓ PASS: Periodic Jobs Example")
EOF

python "$TEST_DIR/test_periodic.py"
echo ""

# Test 3: Conditional Stop Example
echo "=========================================="
echo "Test 3: Conditional Stop Example"
echo "=========================================="

cat > "$TEST_DIR/test_conditional_stop.py" << 'EOF'
import asyncio
import random
from taskforge.scheduler import TaskForgeScheduler

def check_system_load():
    load = random.random()
    print(f"System load: {load:.2f}")
    if load > 0.8:
        scheduler.stop()

scheduler = TaskForgeScheduler()
scheduler.schedule(delay=1, func=check_system_load)

asyncio.run(scheduler.run(show_summary=True))

print("✓ PASS: Conditional Stop Example")
EOF

python "$TEST_DIR/test_conditional_stop.py"
echo ""

# Test 4: Running Multiple Tasks
echo "=========================================="
echo "Test 4: Running Multiple Tasks"
echo "=========================================="

cat > "$TEST_DIR/test_multiple_tasks.py" << 'EOF'
import asyncio
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def task_a():
    print("Task A")

def task_b():
    print("Task B")

scheduler.schedule(delay=1, func=task_a)
scheduler.schedule(delay=3, func=task_b)

asyncio.run(scheduler.run())

print("✓ PASS: Multiple Tasks Example")
EOF

python "$TEST_DIR/test_multiple_tasks.py"
echo ""

# Test 5: Async Functions
echo "=========================================="
echo "Test 5: Async Functions"
echo "=========================================="

cat > "$TEST_DIR/test_async.py" << 'EOF'
import asyncio
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler()

async def fetch_data():
    print("Fetching...")
    await asyncio.sleep(1)
    print("Done!")

scheduler.schedule(delay=1, func=fetch_data)
asyncio.run(scheduler.run())

print("✓ PASS: Async Functions Example")
EOF

python "$TEST_DIR/test_async.py"
echo ""

# Test 6: Function with Arguments
echo "=========================================="
echo "Test 6: Function with Arguments"
echo "=========================================="

cat > "$TEST_DIR/test_with_args.py" << 'EOF'
import asyncio
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

scheduler.schedule(delay=1, func=greet, "Alice", greeting="Hi")
asyncio.run(scheduler.run())

print("✓ PASS: Function with Arguments Example")
EOF

python "$TEST_DIR/test_with_args.py"
echo ""

# Summary
echo "=========================================="
echo "✓ All tests passed!"
echo "=========================================="
echo ""
echo "TaskForge tutorial examples are working correctly."
echo ""
