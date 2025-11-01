weight=float(input("enter your body weight in kilograms"))
height=float(input("enter you body height in meters"))
BMI=weight/height**2
if BMI<18.5:
    print("you are underweight")
elif 18.5<=BMI<=24.9:
    print("you are physically fit")
else:
    print(" you are overweight")