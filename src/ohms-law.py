# Electrical Calculator
# Ohm's Law and Electric Power


def ohms_law():
    print("\n--- Ohm's Law Calculator---")
    print("1. Find Voltage ")
    print("2. Find Current ")
    print("3. Find Resistance ")
    choice = input("What do You want to calculate?")

    if choice == "1":
        i = float(input("Enter The Value of current: "))
        r = float(input("Enter the value of resistance: "))
        v = i*r
        print(f"Your voltage is {v} volts")

    elif choice == "2":
        v = float(input("Enter the value of voltage: "))
        r = float(input("Enter the value of resistance: "))

        if r == 0:
            print("Resistance cannot be zero")
        else:
            i = v/r
            print(f"Your current is {i} amperes")

    elif choice == 3:
        v = float(input("Enter the value of voltage: "))
        i = float(input("Enter The Value of current: "))

        if i == 0:
            print("i cannot be zero")
        else:
            r = v/i
            print("Your resistance is {r} ohms")

    else:
        print("Please selects a valid number")

def power_calculator():
        print("\n ---Electric Power Claculator---")
        print("1. P = V x I")
        print("2. P = I x I x R")
        print("3. P = V x V / R")

        choice = input("Enter The number for the formula you want to use")

        if choice == "1":
            v = float(input("Enter voltage V (volts): "))
            i = float(input("Enter current I (amps): "))
            p = v * i
            print("Power P =", p, "watts")

        elif choice == "2":
            i = float(input("Enter current I (amps): "))
            r = float(input("Enter resistance R (ohms): "))
            p = i * i * r
            print("Power P =", p, "watts")

        elif choice == "3":
            v = float(input("Enter voltage V (volts): "))
            r = float(input("Enter resistance R (ohms): "))
            if r == 0:
                print("Resistance cannot be zero")
            else:
                p = v * v / r
                print("Power P =", p, "watts")

        else:
            print("Please select a correct number")


# Main program:

print("Welcome to the Electrical Calculator")

while True:
    print("\n Menu:")
    print("1 - Ohm's Law Calculator")
    print("2 - Power Calculator")
    print("0 - Exit the calculator")

    option = input("Enter the calculator Number you want to use: ")

    if option == "1":
        ohms_law()
    elif option == "2":
        power_calculator()
    elif option == "0":
        print("Thanks for stoping by")
        break
    else:
        print("Enter a valid Number")

    