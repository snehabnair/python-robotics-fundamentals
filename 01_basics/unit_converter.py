"""
Unit Converter
Converts a distance in metres to centimetres and feet.

Concept: performing multiple calculations from a single input.
Formulas: centimetres = metres * 100
          feet = metres * 3.28084
"""

distance_in_meters = float(input("Enter the distance in metres: "))

centimeters = distance_in_meters * 100
feet = distance_in_meters * 3.28084

print(f"{distance_in_meters} metres is:")
print(f"{centimeters} centimetres")
print(f"{feet} feet")
