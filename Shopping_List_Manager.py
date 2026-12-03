groceries = set()

while True:
    choice = int(input("1 add, 2 remove, 3 show, 0 quit: "))

    if choice == 1:
        item = input("Item: ").strip().lower()
        groceries.add(item)

    elif choice == 2:
        item = input("Item: ").strip().lower()
        
        groceries.remove(item)

    elif choice == 3:
        for num, grocery in enumerate(sorted(groceries)): 
            print(f"{num + 1}. {grocery}")

    elif choice == 0:
        break
