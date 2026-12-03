sec = float(input("Seconds: "))

hours = sec//3600
h_mod = sec % 3600
minutes = h_mod // 60 
leftover_seconds = h_mod % 60


print(f"{hours:.0f}h, {minutes:.0f}min, {leftover_seconds:.0f}s")
