# TaskForge (Corrected README)

TaskForge is a simple async in-process scheduler for lightweight background jobs.

## Installation (Cross-platform)

This repository includes a Python package `taskforge` that can be used directly from the source tree.

- Create a virtual environment and install dependencies:

Bash / macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

PowerShell (Windows):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Note: There is no external Redis broker or CLI installed by default — TaskForge runs in-process.

---

## Quick Start

Use the correct class and method names: import TaskForgeScheduler from `taskforge` and call `schedule`, `run`, and `run_periodic` as demonstrated below.

```python
import asyncio
from datetime import datetime
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def say_hello(name, emoji="👋"):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

# Add a delayed job (delay in seconds)
scheduler.schedule(2, say_hello, "Alice")

# Run the scheduled jobs
asyncio.run(scheduler.run(show_summary=True))
```

---

## Periodic Jobs

Use `run_periodic` with `stop_after` to repeat the job a certain number of times.

```python
import asyncio, time
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler("periodic")

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

# Run greet every 3 seconds, 2 times
asyncio.run(scheduler.run_periodic(interval=3, func=greet, stop_after=2))
```

---

## Conditional stop example

The API supports stopping the scheduler using `stop()` from within a task.

```python
import asyncio, random
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def check_system_load():
    load = random.random()
    if load > 0.8:
        # stop other periodic/delayed tasks
        scheduler.stop()
    print("System load:", load)

scheduler.schedule(1, check_system_load)
asyncio.run(scheduler.run(show_summary=True))
```

---

## Running examples and tests

- Examples are available in the `examples/` directory as independent programs — use the local interpreter to run them.

- The project includes a cross-platform `setup.sh` and `run_tests.sh` to help setup a venv and execute examples. On Windows, prefer running `setup.sh` commands in PowerShell with the Activates command shown above.

## Notes & Limitations

- The current implementation is an in-process scheduler — there is no external broker (Redis) used or required.
- There is no CLI entrypoint or logging to a file by default — the scheduler prints to stdout.
- The API is intentionally minimal: `TaskForgeScheduler` provides `schedule`, `run`, `run_periodic`, and `stop` methods.

---

If you'd like me to add a CLI, persistent storage, or Redis-backed broker, I can prepare an implementation plan and patch.
