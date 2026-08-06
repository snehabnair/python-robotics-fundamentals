"""
Speed Calculator
Calculates speed from distance and time.

Concept: input(), type conversion with float(), f-strings.
Formula: speed = distance / time
"""

name = input("Enter robot name: ")
distance = float(input("Enter distance in metres: "))
time = float(input("Enter time in seconds: "))

speed = distance / time

print(f"{name} travelled {distance}m in {time}s at a speed of {speed} m/s")
