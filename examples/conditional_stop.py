import asyncio, random
from taskforge import TaskForgeScheduler

scheduler = TaskForgeScheduler()

def check_system_load():
    load = random.random()
    if load > 0.8:
        scheduler.stop()
    print("System load:", load)

scheduler.schedule(0.2, check_system_load)

if __name__ == '__main__':
    asyncio.run(scheduler.run(show_summary=True))
