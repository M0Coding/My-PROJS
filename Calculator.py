import math

class ScientificCalculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero!"
        return a / b

    def power(self, base, exponent):
        return math.pow(base, exponent)

    def square_root(self, num):
        if num < 0:
            return "Error: Negative square root!"
        return math.sqrt(num)

calc = ScientificCalculator()
print("Addition (5 + 3):", calc.add(5, 3))
print("Power (2 ^ 3):", calc.power(2, 3))
print("Square Root (16):", calc.square_root(16))