# TaskForge

TaskForge is an elegant async scheduler for lightweight background jobs.

## Installation

### Unix/Linux/macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### Windows (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
```

### Windows (Command Prompt)
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
pip install -e .
```

## Quick Start

```python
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
```

Output:
```
[14:23:45] Hello Alice 👋
Executed 1 task(s) in 2.05s
```

## Periodic Jobs

For recurring tasks at regular intervals:

```python
import asyncio
import time
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler("periodic")

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

# Run a task every 3 seconds, execute 2 times total
asyncio.run(scheduler.run_periodic(interval=3, func=greet, stop_after=2))
```

Output:
```
[14:24:10] Greetings!
[14:24:13] Greetings!
```

## Conditional Stop Example

Stop task execution based on runtime conditions:

```python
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
```

## API Reference

### TaskForgeScheduler(name="default")
Main scheduler class for managing background tasks.

**Parameters:**
- `name` (str): Optional name for the scheduler instance

**Methods:**

#### schedule(delay, func, *args, **kwargs)
Schedule a single delayed task.

**Parameters:**
- `delay` (int/float): Delay in seconds before execution
- `func` (callable): Function to execute (can be sync or async)
- `*args`: Positional arguments for func
- `**kwargs`: Keyword arguments for func

**Raises:**
- `TypeError` if func is not callable

**Example:**
```python
scheduler.schedule(delay=5, func=print, "Task executed!")
```

#### run(show_summary=False)
Execute all scheduled tasks sequentially. This is an async method.

**Parameters:**
- `show_summary` (bool): Print execution time summary (default: False)

**Returns:** Coroutine (must be awaited or run with asyncio.run())

**Example:**
```python
asyncio.run(scheduler.run(show_summary=True))
```

#### run_periodic(interval, func, stop_after=3, *args, **kwargs)
Execute a function periodically at regular intervals. This is an async method.

**Parameters:**
- `interval` (int/float): Seconds between each execution
- `func` (callable): Function to execute (can be sync or async)
- `stop_after` (int): Number of times to execute (default: 3)
- `*args`: Positional arguments for func
- `**kwargs`: Keyword arguments for func

**Returns:** Coroutine (must be awaited or run with asyncio.run())

**Example:**
```python
async def backup():
    print("Backing up...")

asyncio.run(scheduler.run_periodic(interval=60, func=backup, stop_after=5))
```

#### stop()
Stop the scheduler. Used to interrupt long-running tasks.

**Example:**
```python
def critical_check():
    if error_detected():
        scheduler.stop()

scheduler.schedule(delay=1, func=critical_check)
```

## Common Patterns

### Running Multiple Tasks

```python
import asyncio
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def task_a():
    print("Task A")

def task_b():
    print("Task B")

scheduler.schedule(delay=1, func=task_a)
scheduler.schedule(delay=3, func=task_b)

# Both tasks execute sequentially
asyncio.run(scheduler.run())
```

### Async Functions

```python
import asyncio
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler()

async def fetch_data():
    print("Fetching...")
    await asyncio.sleep(2)
    print("Done!")

scheduler.schedule(delay=1, func=fetch_data)
asyncio.run(scheduler.run())
```

### Function with Arguments

```python
import asyncio
from taskforge.scheduler import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

# Pass arguments as *args and **kwargs
scheduler.schedule(delay=1, func=greet, "Alice", greeting="Hi")
asyncio.run(scheduler.run())
```

## Notes

- TaskForge uses Python's built-in `asyncio` for scheduling
- All tasks within a scheduler instance execute sequentially
- Both synchronous and asynchronous functions are supported
- The `stop()` method can be called from within a task to halt execution
- No external dependencies required (Python 3.7+)

## Requirements

- Python 3.7 or higher
- No external dependencies (uses Python standard library only)
