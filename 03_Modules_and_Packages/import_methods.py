# Method 1: Import entire module
import math

print("Square root:", math.sqrt(36))

# Method 2: Import specific function
from math import factorial

print("Factorial:", factorial(5))

# Method 3: Import using alias
import math as m

print("Power:", m.pow(2, 3))
