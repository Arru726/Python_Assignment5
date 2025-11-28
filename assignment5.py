import math

a = float(input("Enter a positive number: "))
print("Logarithm of", a, "is", math.log(a))
print("Square root of", a, "is", math.sqrt(a))

angle = float(input("Enter an angle in degrees: "))
radians = math.radians(angle)
print("Sine of", angle, "degrees is", math.sin(radians))
print("Cosine of", angle, "degrees is", math.cos(radians))

b = float(input("Enter any number (postivie or negative): "))
print("Absolute value of ", b, "is", abs(b))
