print("Inch to Centimeter Converter")
print("Enter a negative value to stop.")

while True:
    try:
        inches = float(input("Enter value in inches: "))
        if inches < 0:
            print("Negative value entered. Exiting.")
            break
        centimeters = inches * 2.54
        print(f"{inches} inches is equal to {centimeters:.2f} centimeters.")
    except ValueError:
        print("Invalid input. Please enter a number.")