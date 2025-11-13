import asyncio
from datetime import datetime
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def say_hello(name, emoji="👋"):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

scheduler.schedule(0.2, say_hello, "Alice")

if __name__ == '__main__':
    asyncio.run(scheduler.run(show_summary=True))
