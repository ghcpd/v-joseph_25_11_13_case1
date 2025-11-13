import asyncio
import inspect
import time
from datetime import datetime

class TaskForgeScheduler:
    def __init__(self, name="default"):
        self.name = name
        self.tasks = []
        self._stopped = False

    def schedule(self, delay, func, *args, **kwargs):
        if not callable(func):
            raise TypeError("func must be callable")
        self.tasks.append((delay, func, args, kwargs))

    async def run(self, show_summary=False):
        if not self.tasks:
            print("No tasks to run.")
            return
        start = datetime.now()
        for delay, func, args, kwargs in self.tasks:
            await asyncio.sleep(delay)
            if inspect.iscoroutinefunction(func):
                await func(*args, **kwargs)
            else:
                func(*args, **kwargs)
        if show_summary:
            print(f"Executed {len(self.tasks)} task(s) in {(datetime.now()-start).total_seconds():.2f}s")

    async def run_periodic(self, interval, func, stop_after=3, *args, **kwargs):
        for _ in range(stop_after):
            if self._stopped:
                break
            if inspect.iscoroutinefunction(func):
                await func(*args, **kwargs)
            else:
                func(*args, **kwargs)
            await asyncio.sleep(interval)

    def stop(self):
        self._stopped = True
