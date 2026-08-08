Height=float(input("enter your height in m:"))
Weight=float(input("enter your weight in kg:"))
bmi=Height/Weight**2
if bmi<18.5:
    print("the individual is underweight")
elif bmi<24.9:
    print("the individual is normal")
elif bmi<29.9:
    print("the individual is overweight")
else:
    print("the individual is obese")