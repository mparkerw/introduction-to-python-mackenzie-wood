grades = {
    "Anna": [18,17,19],
    "Cate": [9,11,8],
    "Trinity": [14,11,12]
}

best_avg = 0
best_avg_name = ""

for name,value in grades.items():
    avg = sum(value) / len(value)
    print(f"{name} {avg:.1f}")
    if avg > best_avg:
        best_avg = avg
        best_avg_name = name

print("Best:", best_avg_name)
