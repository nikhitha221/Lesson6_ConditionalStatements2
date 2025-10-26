weight = float(input("Enteer your weight in kg"))
height = float(input("Enter your height in m"))
bmi = weight / (height**2)
print("Your bmi is" , bmi)
if bmi <= 18.9:
    print("You are underweight")
elif bmi <= 24.9:
    print("You are normal")
elif bmi <= 29.9:
    print("You are overweight")
elif bmi <=34.9:
    print("You are obese")
else:
    print("You are extremely obese")