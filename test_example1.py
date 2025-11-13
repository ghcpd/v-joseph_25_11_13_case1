#!/usr/bin/env python3
"""Test Example 1: Quick Start from README"""
import sys
import traceback
from datetime import datetime

print("=" * 60)
print("TEST 1: Quick Start Example")
print("=" * 60)

try:
    # This is what README says to do:
    from taskforge import Scheduler
    
    scheduler = Scheduler()
    
    def say_hello(name, emoji="👋"):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Hello {name} {emoji}")
    
    # Add a delayed job
    scheduler.schedule_task(delay=2, func=say_hello, args=("Alice",))
    
    scheduler.start_all(show_logs=True)
    print("\n✓ PASS: Example 1 executed successfully")
    
except Exception as e:
    print(f"\n✗ FAIL: Example 1")
    print(f"Error: {e}")
    traceback.print_exc()
