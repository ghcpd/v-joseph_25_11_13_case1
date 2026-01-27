#!/usr/bin/env python3
"""Verify corrected example 2: Periodic Jobs"""
import asyncio
import time
from taskforge.scheduler import TaskForgeScheduler

print("=" * 60)
print("VERIFICATION: Corrected Periodic Jobs Example")
print("=" * 60)

try:
    scheduler = TaskForgeScheduler("periodic")
    
    async def greet():
        print(f"[{time.strftime('%H:%M:%S')}] Greetings!")
    
    asyncio.run(scheduler.run_periodic(interval=1, func=greet, stop_after=2))
    
    print("\n✓ PASS: Corrected example works!")
except Exception as e:
    print(f"\n✗ FAIL: {e}")
    import traceback
    traceback.print_exc()
