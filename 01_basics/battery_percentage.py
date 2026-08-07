"""
Battery Percentage
Calculates remaining battery as a percentage of capacity.

Concept: arithmetic operators, percentage calculation.
Formula: percentage = (current / maximum) * 100
"""

current_charge = float(input("Enter current charge (mAh): "))
maximum_capacity = float(input("Enter maximum capacity (mAh): "))

battery_percentage = (current_charge / maximum_capacity) * 100

print(f"Battery is at {battery_percentage}%")
