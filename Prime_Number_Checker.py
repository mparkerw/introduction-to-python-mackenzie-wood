try:
    num = int(input("Number: "))
    flag = False
    if not num > 2:
        print("Please input a value greater than 2")
    else:
        for d in range(2, num):
            if num % d == 0:
                flag = True
                break
            else:
                continue
        if flag == False:
            print(f"{num} is prime")
        else:
            print(f"{num} is divisible by {d}")
            print(f"{num} is not prime")
            
except ValueError:
    print("Please input an integer")