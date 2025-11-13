# TaskForge (Corrected README)

TaskForge is an async scheduler for lightweight background jobs implemented using the Python standard library's `asyncio`.

## Installation (local editable install)

This project currently provides a local package (not on PyPI). Install it into a virtual environment:

```bash
python -m venv .venv
# POSIX (bash/zsh):
# . .venv/bin/activate
# Windows (PowerShell):
# .\.venv\Scripts\Activate.ps1
# Install local package in editable mode using the venv's python directly:
.venv/Scripts/python.exe -m pip install -e .
```

## Quick Start

Important: The package exposes `TaskForgeScheduler` and not `Scheduler`.

```python
# quick_start.py
import asyncio
from datetime import datetime
from taskforge import TaskForgeScheduler

s = TaskForgeScheduler()

def say_hello(name, emoji="👋"):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

# Add a delayed job (use `schedule`, not `schedule_task`)
s.schedule(delay=2, func=say_hello, args=("Alice",))

# Run the scheduler - the `run` method is async; use asyncio.run
asyncio.run(s.run(show_summary=True))
```

## Periodic Jobs

```python
# periodic_example.py
import asyncio
import time
from taskforge import TaskForgeScheduler

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

s = TaskForgeScheduler("periodic")
# Use `run_periodic(interval, func, stop_after=...)` - it is async
asyncio.run(s.run_periodic(interval=3, func=greet, stop_after=2))
```

## Conditional Stop Example

```python
# conditional_stop.py
import asyncio
import random
from taskforge import TaskForgeScheduler

s = TaskForgeScheduler()

def check_system_load():
    load = random.random()
    if load > 0.8:
        s.stop()  # the method is `stop()`, not `stop_all()`
    print("System load:", load)

s.schedule(1, check_system_load)
asyncio.run(s.run(show_summary=True))
```

## Notes & Tips

- This implementation currently does not integrate with Redis or provide a CLI: the `taskforge run` or logs at `logs/taskforge.log` mentioned in older docs are not implemented.
- Use the included `run_examples.py` to execute all tutorial snippets quickly (it uses the local package and `asyncio.run`).
- There are no external runtime dependencies beyond the Python standard library for the scheduler itself; see `requirements.txt` for test or build-time helpers.
