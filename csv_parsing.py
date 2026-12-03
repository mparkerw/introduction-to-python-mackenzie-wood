text = ""
product = ""
value = 0
total = 0
subtotal = 0
qty = 0
with open("products.csv",encoding="utf-8") as p:
    text = p.readlines()
    print(f"{'Product':<10} {'Value':>8}")
    for t in text[1:]:
        product,value,qty = t.split(",")
        subtotal = float(value) * float(qty)
        total += subtotal

        print(f"{product:<10} {subtotal:>8.2f}")

print(f"{'Total':<10} {total:>8.2f}")