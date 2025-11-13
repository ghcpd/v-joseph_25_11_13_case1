#!/usr/bin/env python3
"""Verify corrected example 1: Quick Start"""
import asyncio
from datetime import datetime
from taskforge.scheduler import TaskForgeScheduler

print("=" * 60)
print("VERIFICATION: Corrected Quick Start Example")
print("=" * 60)

try:
    scheduler = TaskForgeScheduler()
    
    def say_hello(name, emoji="👋"):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")
    
    scheduler.schedule(delay=1, func=say_hello, name="Alice")
    asyncio.run(scheduler.run(show_summary=True))
    
    print("\n✓ PASS: Corrected example works!")
except Exception as e:
    print(f"\n✗ FAIL: {e}")
    import traceback
    traceback.print_exc()
