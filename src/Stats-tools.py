# Statistics Calculator
# Mean, Median, Mode, Min, Max, Range, Variance, Standard Deviation

def calculate_mean(data): 
    total = sum(data)
    count = len(data)

    return total/count

def calculate_median(data):
    rearrange_data = sorted(data)
    n = len(rearrange_data)
    middle = n // 2

    if n % 2 == 1:
        return rearrange_data[middle]
    else:
        return (rearrange_data[middle - 1] + rearrange_data[middle]) / 2


def calculate_mode(data): 
    count = {}

    for num in data:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1

    highest = max(count.values())

    if highest == 1:
        return []

    modes = []
    for num in count:
        if count[num] == highest:
            modes.append(num)
    return modes

def calculate_variance(data):
    mean = calculate_mean(data)
    total = 0
    for number in data:
        difference = number - mean
        total = total + difference * difference
    return total / len(data)


def calculate_std_dev(data):
    variance = calculate_variance(data)
    return variance ** 0.5


def get_data():
    text = input("Enter numbers separated by spaces: ")
    parts = text.split()

    data = []
    for part in parts:
        data.append(float(part))
    return data


def show_results(data):
    minimum = min(data)
    maximum = max(data)
    modes = calculate_mode(data)

    print("\n--- Results ---")
    print("Data:", data)
    print("Count:", len(data))
    print("Mean:", round(calculate_mean(data), 4))
    print("Median:", round(calculate_median(data), 4))

    if len(modes) == 0:
        print("Mode: No mode (no value repeats)")
    else:
        print("Mode:", modes)

    print("Minimum:", minimum)
    print("Maximum:", maximum)
    print("Range:", maximum - minimum)
    print("Variance:", round(calculate_variance(data), 4))
    print("Standard Deviation:", round(calculate_std_dev(data), 4))

#  Main Program:

print("Welcome to the Statistics Calculator")

while True:
    print("\n--- Menu ---")
    print("1 - Enter my own data")
    print("2 - Use sample data")
    print("0 - Exit")
    option = input("Enter your choice: ")

    if option == "1":
        data = get_data()
        if len(data) == 0:
            print("You did not enter any numbers")
        else:
            show_results(data)
    elif option == "2":
        sample = [2, 4, 4, 4, 5, 5, 7, 9]
        show_results(sample)
    elif option == "0":
        print("Goodbye!")
        break
    else:
        print("Please select a correct number")
