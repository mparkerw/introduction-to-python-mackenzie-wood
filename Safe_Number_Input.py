def ask_int(message):
    while True:
        text = input(message)
        try:
            return int(text)
        except ValueError:
            print("Please type a number")

age = ask_int("Age: ")
print("Next year: ", age + 1)