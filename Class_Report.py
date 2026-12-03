names = ["Anna","Cate","Trinity", "Zehra"]
grades = [14.5, 17.0, 0, 12.4]
counter = 0

for name, grade in zip(names,grades):
    counter += 1
    if grade >= 10:
        print(f"{counter}. {name}: {grade} PASS")
    else:
        print(f"{counter}. {name}: {grade} FAIL")

    avg = sum(grades)/len(grades)

print(f"Average: {avg:.2f}")