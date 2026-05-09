def length_converter():
    print("\n=== Length Converter ===\n")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Meters to Feet")
    print("4. Feet to Meters")
    print("5. Back to main menu\n")

    choice = input("Enter choice: ")

    if choice == "5":
        return

    try:
        value = float(input("Enter value: "))

        if choice == "1":
            print(f"{value} km = {value * 0.621371:.4f} miles")
        elif choice == "2":
            print(f"{value} miles = {value * 1.60934:.4f} km")
        elif choice == "3":
            print(f"{value} meters = {value * 3.28084:.4f} feet")
        elif choice == "4":
            print(f"{value} feet = {value * 0.3048:.4f} meters")
        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid number!")

def weight_converter():
    print("\n=== Weight Converter ===\n")
    print("1. Kilograms to Pounds")
    print("2. Pounds to Kilograms")
    print("3. Grams to Ounces")
    print("4. Ounces to Grams")
    print("5. Back to main menu\n")

    choice = input("Enter choice: ")

    if choice == "5":
        return

    try:
        value = float(input("Enter value: "))

        if choice == "1":
            print(f"{value} kg = {value * 2.20462:.4f} pounds")
        elif choice == "2":
            print(f"{value} pounds = {value * 0.453592:.4f} kg")
        elif choice == "3":
            print(f"{value} grams = {value * 0.035274:.4f} ounces")
        elif choice == "4":
            print(f"{value} ounces = {value * 28.3495:.4f} grams")
        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid number!")

def temperature_converter():
    print("\n=== Temperature Converter ===\n")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Back to main menu\n")

    choice = input("Enter choice: ")

    if choice == "5":
        return

    try:
        value = float(input("Enter value: "))

        if choice == "1":
            print(f"{value}°C = {(value * 9/5) + 32:.4f}°F")
        elif choice == "2":
            print(f"{value}°F = {(value - 32) * 5/9:.4f}°C")
        elif choice == "3":
            print(f"{value}°C = {value + 273.15:.4f}K")
        elif choice == "4":
            print(f"{value}K = {value - 273.15:.4f}°C")
        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid number!")

def main():
    print("=== Unit Converter ===\n")

    while True:
        print("\nSelect category:")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Exit\n")

        choice = input("Enter choice: ")

        if choice == "1":
            length_converter()
        elif choice == "2":
            weight_converter()
        elif choice == "3":
            temperature_converter()
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice! Try again.")

main()
