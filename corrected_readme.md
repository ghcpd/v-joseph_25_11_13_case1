# TaskForge

TaskForge is a small asyncio scheduler for lightweight background jobs. It keeps the API minimal so you can build delayed or periodic flows without pulling in complex dependencies.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e .
pip install -r requirements.txt
```

For a one-command setup, run `./setup.sh` from the project root.

## Quick Start

```python
from datetime import datetime
from taskforge import Scheduler

scheduler = Scheduler()

def say_hello(name, emoji="👋"):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

# Delayed job, uses small sleeps so the example finishes quickly.
scheduler.schedule_task(2, say_hello, "Alice")

scheduler.start_all(show_summary=True)
```

The scheduler exposes aliases for `schedule_task` and `start_all` so the API feels like a familiar job runner.

## Periodic Jobs

```python
import time
from taskforge import Scheduler

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

scheduler = Scheduler("periodic")
scheduler.run_periodic_task(interval=3, func=greet, repeat=2)
```

Periodic jobs run inside `asyncio.run` and will stop after the requested number of iterations unless you call `stop_all()` from inside the coroutine.

## Conditional Stop Example

```python
import random
from taskforge import Scheduler

scheduler = Scheduler("monitor")

async def check_system_load():
    load = random.random()
    print("System load:", load)
    if load > 0.8:
        scheduler.stop_all()

scheduler.run_periodic_task(interval=1, func=check_system_load, repeat=10)
```

`stop_all()` is the public helper that stops a running periodic loop; it does not affect tasks that have already been scheduled.

## Running the Examples

All of the tutorial snippets are exercised by `./run_tests.sh`, which activates the `.venv` and runs the reference script.

## Tips

- Reuse `Scheduler` or `TaskForgeScheduler`; the two names refer to the same class.
- Keep the `.venv` activation step in your shell (`source .venv/bin/activate`) before invoking new scripts.
- There is no CLI task runner yet, so write small Python scripts or hooks around the scheduler for automation.
