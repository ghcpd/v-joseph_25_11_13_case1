# TaskForge

TaskForge is an elegant async scheduler for lightweight background jobs.

## Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Quick Start
```python
import asyncio
import time
from datetime import datetime
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def say_hello(name, emoji="👋"):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

scheduler.schedule(delay=2, func=say_hello, name="Alice")

# Run scheduled jobs
asyncio.run(scheduler.run(show_summary=True))
```

## Periodic Jobs
```python
import asyncio
import time
from taskforge import TaskForgeScheduler

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

scheduler = TaskForgeScheduler("periodic")
asyncio.run(scheduler.run_periodic(interval=3, func=greet, stop_after=2))
```

## Conditional Stop Example
```python
import asyncio, random
from datetime import datetime
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler("load-check")

def check_system_load():
    load = random.random()
    if load > 0.8:
        scheduler.stop()
    print(f"[{datetime.now().strftime('%H:%M:%S')}] System load: {load:.2f}")

scheduler.schedule(1, check_system_load)
asyncio.run(scheduler.run(show_summary=True))
```
