weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

bmi = weight / (height ** 2)

if bmi < 18.5: 
    print(f"BMI: {bmi:.1f} (Underweight)")
elif bmi <= 25:
    print(f"BMI: {bmi:.1f} (Normal)")
elif bmi <= 30:
    print(f"BMI: {bmi:.1f} (Overweight)")
elif bmi > 30:
    print(f"BMI: {bmi:.1f} (Obese)")

