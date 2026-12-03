try:
    num = int(input("Table of: "))
    if not num > 0:
        print("Please input value greater than 0") 
    else:
        for i in range(1,num+1):
            print(f"{num} x {i} = {num * i}")

except ValueError:
    print("Please input an integer")