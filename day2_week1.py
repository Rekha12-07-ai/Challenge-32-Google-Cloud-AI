

import sys
import platform
from datetime import datetime

print("ENVIRONMENT VERIFICATION")
print("------------------------")
print("Python version:", sys.version)
print("Operating system:", platform.system())
print("System release:", platform.release())
print("Verification time:", datetime.now())

numbers = [10, 20, 30, 40, 50]
total = sum(numbers)
average = total / len(numbers)

print("\nCalculation test")
print("Numbers:", numbers)
print("Total:", total)
print("Average:", average)

if total == 150:
    print("Calculation test: PASS")
else:
    print("Calculation test: FAIL")
