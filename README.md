# TaskForge

TaskForge is an elegant async scheduler for lightweight background jobs.

## Installation
```bash
python3 -m venv .env
source .env/bin/activate
pip install taskforge redis
```

## Quick Start
```python
from taskforge import Scheduler

scheduler = Scheduler()

def say_hello(name, emoji="👋"):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

# Add a delayed job
scheduler.schedule_task(delay=2, func=say_hello, args=("Alice",))

scheduler.start_all(show_logs=True)
```

## Periodic Jobs
```python
import asyncio

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

scheduler = Scheduler("periodic")
scheduler.run_periodic_task(interval=3, func=greet, repeat=2)
```

## Conditional Stop Example
```python
def check_system_load():
    load = random.random()
    if load > 0.8:
        scheduler.stop_all()
    print("System load:", load)

scheduler.schedule_task(1, check_system_load)
scheduler.run(show_summary=True)
```

## Tips
- You can run TaskForge as a CLI tool using:
```bash
taskforge run --config sample.yml
```
- Logs are automatically stored in `logs/taskforge.log`
