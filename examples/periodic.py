import asyncio, time
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler('periodic')

async def greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

if __name__ == '__main__':
    asyncio.run(scheduler.run_periodic(interval=0.1, func=greet, stop_after=3))
