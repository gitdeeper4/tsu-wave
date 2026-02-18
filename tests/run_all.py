#!/usr/bin/env python3
"""
TSU-WAVE Test Runner
Run all tests from one place
"""

import os
import sys
import subprocess

# Colors for output
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_header(text):
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}{text}{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")

def run_test(file_name):
    print_header(f"Running: {file_name}")
    result = subprocess.run([sys.executable, file_name], capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(f"{RED}Errors:{RESET}\n{result.stderr}")
    return result.returncode == 0

# List of test files
tests = [
    'test_params.py',
    'tsuwave_mini.py', 
    'tsuwave_light.py',
    'tsuwave_improved.py',
    'test_physics.py'
]

print_header("🌊 TSU-WAVE Test Suite")
print(f"Found {len(tests)} test files in tests/ directory")

passed = 0
failed = 0

for test in tests:
    if os.path.exists(test):
        if run_test(test):
            print(f"{GREEN}✅ {test} PASSED{RESET}")
            passed += 1
        else:
            print(f"{RED}❌ {test} FAILED{RESET}")
            failed += 1
    else:
        print(f"{YELLOW}⚠️  {test} not found{RESET}")

print_header("📊 Summary")
print(f"Total tests: {len(tests)}")
print(f"{GREEN}Passed: {passed}{RESET}")
print(f"{RED}Failed: {failed}{RESET}")

if os.path.exists('quick_test.py'):
    print(f"\n{YELLOW}Note: quick_test.py found but not run (use python quick_test.py){RESET}")

print(f"\n{BLUE}To run individual tests:{RESET}")
print("  python tests/test_params.py")
print("  python tests/tsuwave_light.py")
print("  python tests/tsuwave_improved.py")
