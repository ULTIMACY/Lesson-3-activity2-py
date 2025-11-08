weight = int(input("Enter your weight in kg: "))
height = int(input("Enter your height in cm: "))

BMI = (weight)/(height/100)**2

print("Your BMI is: ", BMI)

if (BMI < 18.4):
    print("You are underweight.")
elif (BMI <= 24.9):
    print("You are healthy.")
elif (BMI <= 29.9):
    print("You are overweight.")
elif (BMI <= 34.9):
    print("You are obese.")
elif (BMI <= 39):
    print("You are severly obese.")