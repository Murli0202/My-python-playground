#!/usr/bin/env python3
"""Calculate wake times based on sleep cycles."""

try:
    hour = int(input("Bedtime hour (24-hour format): "))
    minute = int(input("Bedtime minute: "))
except ValueError:
    raise SystemExit("Please enter whole numbers.")

if not 0 <= hour <= 23 or not 0 <= minute <= 59:
    raise SystemExit("Invalid bedtime.")

total = hour * 60 + minute
print("Suggested wake times:")
for cycles in (6, 5, 4):
    wake = (total + cycles * 90) % (24 * 60)
    print(f"{cycles} cycles: {wake // 60:02d}:{wake % 60:02d}")
