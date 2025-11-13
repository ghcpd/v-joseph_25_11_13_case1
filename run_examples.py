import asyncio
import time
import random
from datetime import datetime

from taskforge import TaskForgeScheduler


def run_quick_start():
    print('--- Quick Start test ---')
    s = TaskForgeScheduler()

    def say_hello(name, emoji="👋"):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")

    s.schedule(0.2, say_hello, "Alice")
    # run the scheduler which is async
    asyncio.run(s.run(show_summary=True))
    print('Quick Start test: OK')


async def periodic_greet():
    print(f"[{time.strftime('%H:%M:%S')}] Greetings!")


def run_periodic_test():
    print('--- Periodic test ---')
    s = TaskForgeScheduler('periodic')
    # run the periodic scheduler for 2 intervals
    asyncio.run(s.run_periodic(interval=0.2, func=periodic_greet, stop_after=2))
    print('Periodic test: OK')



def run_conditional_stop():
    print('--- Conditional Stop test ---')
    s = TaskForgeScheduler()

    def check_system_load():
        load = random.random()
        if load > 0.8:
            print('Load high -> stopping scheduler')
            s.stop()
        print('System load:', load)

    s.schedule(0.1, check_system_load)
    # schedule a few extra tasks to test stopping
    s.schedule(0.4, lambda: print('Late task should run only if not stopped'))
    asyncio.run(s.run(show_summary=True))
    print('Conditional Stop test: OK')


if __name__ == '__main__':
    try:
        run_quick_start()
        run_periodic_test()
        run_conditional_stop()
        print('\nAll example checks done')
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise
