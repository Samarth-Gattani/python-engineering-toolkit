# Engineering Unit converter

# Category	Conversions
# Length	mm ↔ cm ↔ m ↔ km
# Mass	g ↔ kg
# Temperature	°C ↔ °F
# Speed	km/h ↔ m/s

def length():
    print("\n---LENGTH CONVERTER---")
    print("1. mm ")
    print("2. cm ")
    print("3. m ")
    print("4. km ")
    convert = input("Please choose the unit you would like to convert:") 
    conv2 = input("Please choose the unit you would like to convert into: ")
    num = int(input("Now enter the number here: "))


    if convert == "1" and conv2 == "1":
        print(f"Your answer is same {num} mm")

    elif convert == "1" and conv2 == "2":
        num = num/10
        print(f"Your answer is {num} cm")



print("Welcome to the unit converter")
print("Please choose one of the option from below")
print("1. Length converter")
print("2. mass converter")
print("3. weight converter")
print("4. speed converter")
choice = input("Enter the option: ")

if choice == "1":
    length()
else:
    print("Not available")