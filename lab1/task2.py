import math

x = float(input("x = "))
t = float(input("t = "))
z = (9 * math.pi * t + 10 * math.cos(x)) / (math.sqrt(t) - abs(math.sin(t))) * math.exp(x)
print(f"Z = {z:.2f}")
