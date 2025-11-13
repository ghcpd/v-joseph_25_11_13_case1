#!/usr/bin/env python3
"""Verify corrected example 3: Conditional Stop"""
import asyncio
import random
from taskforge.scheduler import TaskForgeScheduler

print("=" * 60)
print("VERIFICATION: Corrected Conditional Stop Example")
print("=" * 60)

try:
    scheduler = TaskForgeScheduler()
    
    def check_system_load():
        load = random.random()
        print(f"System load: {load:.2f}")
        if load > 0.8:
            scheduler.stop()
    
    scheduler.schedule(delay=1, func=check_system_load)
    asyncio.run(scheduler.run(show_summary=True))
    
    print("\n✓ PASS: Corrected example works!")
except Exception as e:
    print(f"\n✗ FAIL: {e}")
    import traceback
    traceback.print_exc()
