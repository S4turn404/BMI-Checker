weight = float(input("Enter your weight in kg: "))
hight = float(input("Enter your hight in meters: "))

bmi = weight / hight**2

if bmi < 18.5:
    print("You are underweight.")
elif bmi >= 18.5 and bmi <= 24.9:
    print("You are at a healthy weight.")
elif bmi > 24.9 and bmi <= 29.9:
    print("You are overweight.")
elif bmi > 29.9 and bmi <= 34.9:
    print("You are obese.")
else:
    print("You are extremly obese")