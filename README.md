# python-engineering-toolkit

A collection of small Python projects for engineering calculations. This is my first Python project, built while learning the language.

## Project structure

python-engineering-toolkit/
├── README.md
├── instructions.txt
├── .gitignore
└── src/
    ├── electrical_calculator.py
    └── unit_converter.py


Run all commands from the main project folder (the one containing `README.md`).

## Projects

1. [Electrical Calculator](#project-1-electrical-calculator)
2. [Unit Converter](#project-2-unit-converter)
3. Statistics (coming soon)
4. CSV Analyzer (coming soon)

---

## Project 1: Electrical Calculator

A command-line calculator for basic electrical formulas.

### Features

- **Ohm's Law (V = I x R):** find voltage, current or resistance
- **Electric Power:** calculate power using
  - P = V x I
  - P = I x I x R
  - P = V x V / R
- Menu that keeps running until you choose to exit
- Checks for division by zero

### How to run


python src/electrical_calculator.py

### Example

--- Ohm's Law Calculator ---
1. Find Voltage (V)
2. Find Current (I)
3. Find Resistance (R)
What do you want to find? 2
Enter voltage V (volts): 12
Enter resistance R (ohms): 4
Current I = 3.0 amps

## Project 2: Unit Converter

A command-line tool that converts values between common units.

### Supported conversions

| Category    | Units                  |
|-------------|------------------------|
| Length      | mm, cm, m, km          |
| Mass        | g, kg                  |
| Temperature | Celsius, Fahrenheit    |
| Speed       | km/h, m/s              |

### Features

- Converts between any pair of units within a category
- Uses a base unit (meter, kilogram, m/s) so every pair works with the same two-step formula
- Separate formula for temperature, since Celsius and Fahrenheit use an offset
- Accepts upper or lower case unit names (for example `KM` or `km`)
- Rejects units that are not in the list
- Menu that keeps running until you choose to exit

### How to run

python src/unit_converter.py

### Example

--- Menu ---
1 - Length (mm, cm, m, km)
2 - Mass (g, kg)
3 - Temperature (C, F)
4 - Speed (km/h, m/s)
0 - Exit
Enter your choice: 1

--- Length Converter ---
Available units:
- mm
- cm
- m
- km
Convert from: cm
Convert to: km
Enter value: 250
250.0 cm = 0.0025 km

### How it works

Each unit is converted through a base unit:

result = (value x factor_of_from_unit) / factor_of_to_unit

Example: 250 cm to km
1. 250 x 0.01 = 2.5 m (convert to meters)
2. 2.5 / 1000 = 0.0025 km (convert to kilometers)

Temperature formulas used :
-> F = C x 9/5 + 32
-> C = (F - 32) x 5/9

### Quick tests

| Conversion       | Expected result |
|------------------|-----------------|
| 5 km to m        | 5000            |
| 250 cm to km     | 0.0025          |
| 2 kg to g        | 2000            |
| 100 C to F       | 212             |
| 32 F to C        | 0               |
| 36 km/h to m/s   | 10              |

### Known limitations

- Typing letters instead of a number makes the program stop with an error
- Only converts within one category (for example, km to kg is not possible)

---

## Requirements

- Python 3 (no extra libraries needed)

## What I learned

- Functions (`def`) and parameters
- Dictionaries and looking up values with `dictionary[key]`
- `for` loops, `if / elif / else` and `while` loops
- User input with `input()` and converting with `float()`
- Handling division by zero

## Planned projects

- Statistical Calculator (mean, median, range, variance, standard deviation)
- CSV analyzer

## Author

Samarth Gattani