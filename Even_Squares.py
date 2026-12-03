#squares = [n ** 2 for n in range(1,11) if n % 2 == 0]
#print(squares)

names = ["Ana", "Benjamin", "Chloé"]
lengths = {n: len(n) for n in names}
print(lengths)

long_names = [n for n in names if len(n)>3]
print(long_names)