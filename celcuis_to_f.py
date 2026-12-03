def c_to_f(c):
    f = (float(c) * 9/5) +32
    return f

intp = input("Temp in Celcius: ")
final = c_to_f(intp)

print(final)