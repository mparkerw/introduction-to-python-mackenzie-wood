try:
    while True:
        num = float(input("Grade (0 - 20) "))
        if num < 0 or num > 20:
            print("Invalid, try again")
            continue
        else:
            break
    print(f"Grade Saved: {num}")
except ValueError:
    print("Please input an integer or a float")
