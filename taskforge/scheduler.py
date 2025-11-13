import asyncio
import inspect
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

    def schedule_task(self, delay, func, *args, **kwargs):
        """Alias for scheduling a single delayed job."""
        return self.schedule(delay, func, *args, **kwargs)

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
            print(
                f"Executed {len(self.tasks)} task(s) in "
                f"{(datetime.now()-start).total_seconds():.2f}s"
            )

    def start_all(self, show_summary=False):
        """Run all scheduled tasks from the main thread."""
        asyncio.run(self.run(show_summary=show_summary))

    async def run_periodic(self, interval, func, stop_after=3, *args, **kwargs):
        self._stopped = False
        for _ in range(stop_after):
            if self._stopped:
                break
            if inspect.iscoroutinefunction(func):
                await func(*args, **kwargs)
            else:
                func(*args, **kwargs)
            await asyncio.sleep(interval)

    def run_periodic_task(self, interval, func, repeat=3, *args, **kwargs):
        """Helper that mirrors the interface in the documentation."""
        asyncio.run(
            self.run_periodic(
                interval=interval, func=func, stop_after=repeat, *args, **kwargs
            )
        )

    def stop(self):
        self._stopped = True

    def stop_all(self):
        """Stop the periodic scheduler loop."""
        self.stop()
