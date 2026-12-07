"""ELECTRICAL ENGINEERING CALCULATOR 
Part of : python-engineering-toolkit
Features: Ohm's Law, Electric power 
"""

def get_number(prompt):

    while True:
        text = input(prompt).strip()
        if text == "":
            return None
        try :
            return float(text)
        except ValueError:
            print("Please Enter a valid Number")


def ohms_law():
    print("\n--- Ohm's Law Calculator(V = I*R)")
    print("Enter any TWO values. Leave the unknown one blank and press Enter.")

    v = get_number("V(volts): ")
    i = get_number("I(ampere): ")
    r = get_number("R (ohms): ")
    
