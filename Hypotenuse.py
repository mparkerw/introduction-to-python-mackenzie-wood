side_a = float(input("side a: "))
side_b = float(input("side b: "))

import math

hyp = math.sqrt(side_a**2 + side_b ** 2)
print(f"{hyp:.2f}")