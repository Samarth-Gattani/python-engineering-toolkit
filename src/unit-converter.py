# Unit Converter
# Length, Mass, Temperature, Speed

# Length base unit = meter (m)
length_units = {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000}
# Mass base unit = Kilogram(kg)
mass_units = {"g": 0.001, "kg": 1}
# speed base unit = m/s
speed_units = {"km/h": 1000 / 3600, "m/s": 1}

def convert_units(units, category_name):
    print("\n---" + category_name + " Converter---")
    print("Available units: ")
    for name in units:
        print("-", name)

    from_unit = input("Convert from: ").strip()
    to_unit = input("convert to: ").strip()

    if from_unit not in units or to_unit not in units:
        print("Unit Entered is invalid. Please try again..")
        return

    value = float(input("ENTER VALUE: "))

    in_base_unit = value*units[from_unit]
    result = in_base_unit / units[to_unit]

    print(value, from_unit, "=", round(result, 4), to_unit)

def temperature_converter():
        print("\n--- Temperature Converter ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        choice = input("Choose an option: ")

        if choice == "1":
            c = float(input("Enter temperature in Celsius: "))
            f = c * 9 / 5 + 32
            print(c, "C =", round(f, 2), "F")
        elif choice == "2":
            f = float(input("Enter temperature in Fahrenheit: "))
            c = (f - 32) * 5 / 9
            print(f, "F =", round(c, 2), "C")
        else:
            print("Please select a correct number")
 
# Main program

print("Welcome to the Unit Converter")

while True:
    print("\n--- Menu ---")
    print("1 - Length (mm, cm, m, km)")
    print("2 - Mass (g, kg)")
    print("3 - Temperature (C, F)")
    print("4 - Speed (km/h, m/s)")
    print("0 - Close the converter")
    option = input("Enter your choice: ")

    if option == "1":
        convert_units(length_units, "Length")
    elif option == "2":
        convert_units(mass_units, "Mass")
    elif option == "3":
        temperature_converter()
    elif option == "4":
        convert_units(speed_units, "Speed")
    elif option == "0":
        print("Goodbye!")
        break
    else:
        print("Please select a correct number")