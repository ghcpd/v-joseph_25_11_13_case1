"""Run the README examples to guard against regressions."""

import asyncio
import random
from datetime import datetime
import time

from taskforge import Scheduler


def quickstart_demo():
    scheduler = Scheduler()

    def say_hello(name, emoji="👋"):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

    scheduler.schedule_task(0.01, say_hello, "Tester")
    asyncio.run(scheduler.run(show_summary=True))


def periodic_demo():
    scheduler = Scheduler("periodic")

    async def greet():
        print(f"[{time.strftime('%H:%M:%S')}] Greetings!")

    scheduler.run_periodic_task(interval=0.01, func=greet, repeat=2)


def stop_demo():
    scheduler = Scheduler("monitor")
    random.seed(0)

    async def check_system_load():
        load = random.random()
        print("System load:", load)
        if load > 0.8:
            scheduler.stop_all()

    scheduler.run_periodic_task(interval=0.01, func=check_system_load, repeat=5)


def main():
    quickstart_demo()
    periodic_demo()
    stop_demo()


if __name__ == "__main__":
    main()
