"""
Chocolate Split
Distributes a number of items equally among robots and reports the remainder.

Concept: integer division (//) and modulo (%) for discrete quantities.
Formulas: each_robot_gets = chocolates // robots
          left_over = chocolates % robots
"""

chocolates = int(input("Enter the number of chocolates: "))
robots = int(input("Enter the number of robots: "))

each_robot_gets = chocolates // robots
left_over = chocolates % robots

print(f"Each robot gets {each_robot_gets}, {left_over} left over")
