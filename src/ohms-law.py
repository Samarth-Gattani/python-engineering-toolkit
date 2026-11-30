import math

print("Welcome to Electrical calculator")
print("\n To use Ohm's Law Calculator type 1")

print("\n To use Power Calculator type 2")

a = int(input("Enter your number: "))

dict = {a}

for num in dict:
    if num ==  1:
        print("---Ohm's Law Calculator---")
    elif num == 2:
        print("---Electric Power Calculator---")
    else:
        print("Please Select correct number")

