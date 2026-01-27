#!/usr/bin/env python3
"""Test Example 2: Periodic Jobs from README"""
import sys
import traceback
import asyncio
import time

print("=" * 60)
print("TEST 2: Periodic Jobs Example")
print("=" * 60)

try:
    from taskforge import Scheduler
    
    async def greet():
        print(f"[{time.strftime('%H:%M:%S')}] Greetings!")
    
    scheduler = Scheduler("periodic")
    scheduler.run_periodic_task(interval=3, func=greet, repeat=2)
    print("\n✓ PASS: Example 2 executed successfully")
    
except Exception as e:
    print(f"\n✗ FAIL: Example 2")
    print(f"Error: {e}")
    traceback.print_exc()
