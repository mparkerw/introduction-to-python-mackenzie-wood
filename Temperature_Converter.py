scale = input("Convert to (C/F): ")
temp = float(input("Temperature: "))

if scale.upper() == "F":
    c = (temp - 32) * (5/9)
    print(f"{temp:.1f}F = {c:.1f}C")
elif scale.upper() == "C":
    f = (temp * 9/5) + 32
    print(f"{temp:.1f}C = {f:.1f}F")
else:
    print("Unknown Direction. Please input C or F")