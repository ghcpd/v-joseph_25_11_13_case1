#!/usr/bin/env python3
"""Test Example 3: Conditional Stop Example from README"""
import sys
import traceback
import random

print("=" * 60)
print("TEST 3: Conditional Stop Example")
print("=" * 60)

try:
    from taskforge import Scheduler
    
    def check_system_load():
        load = random.random()
        if load > 0.8:
            scheduler.stop_all()
        print("System load:", load)
    
    scheduler = Scheduler()
    scheduler.schedule_task(1, check_system_load)
    scheduler.run(show_summary=True)
    print("\n✓ PASS: Example 3 executed successfully")
    
except Exception as e:
    print(f"\n✗ FAIL: Example 3")
    print(f"Error: {e}")
    traceback.print_exc()
