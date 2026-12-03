counts = {}
count = 0
with open("a.txt",encoding="utf-8") as a:
    for line in a:
        print(type(line))
    print(repr(a.read()))

with open("a.txt",encoding="utf-8") as a:
    print((a.readlines()))

# a_set = set()
# for keys in counts:
#     a_set.add(keys)

# b_set = set()
# with open("b.txt",encoding="utf-8") as b:
#     for line in b:
#         for word in line.strip().split():
#             b_set.add(word)

# print("Common:", sorted(a_set & b_set))
# print("Only in a", sorted(a_set - b_set))