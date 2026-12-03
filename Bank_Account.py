balance = 0

try:
    while True:
        print("1) Deposit 2) Balance 0) Quit")
        choice = int(input("Choice: "))
        if choice == 1:
            amt = float(input("Amount? "))
            #print("Choice:", choice)
            balance += amt
            # print("Balance:",balance)
    
        elif choice == 2:
            #print("Choice:", choice)
            print(f"Balance: {balance:.2f}")
    
        elif choice == 0:
            print("Goodbye!")
            break
        else:
            print("Invalid Choice")
except ValueError:
    print("Incorrect Input")
