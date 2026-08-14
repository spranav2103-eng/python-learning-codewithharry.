heading = "TEMPERATURE CONVERTER"

print(heading.center(50, "-"))


print("choose the conversion and input the value you want to convert")

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Celsius to Kelvin")
print("4. Kelvin to Celsius")
print("5. Fahrenheit to Kelvin")
print("6. Kelvin to Fahrenheit")

choice = input("Enter your choice (1-6): ")

if choice == "1":
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"THE TEMPERATURE IN FARENHEIT IS {fahrenheit}")

if choice == "2":
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"THE TEMPERATURE IN CELSIUS IS {celsius}")

if choice == "3":
    celsius = float(input("Enter temperature in Celsius: "))
    kelvin = celsius + 273.15
    print(f"THE TEMPERATURE IN KELVIN IS {kelvin}")

if choice == "4":
    kelvin = float(input("Enter temperature in Kelvin: "))
    celsius = kelvin - 273.15
    print(f"THE TEMPERATURE IN CELSIUS IS {celsius}")

if choice == "5":
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    kelvin = (fahrenheit - 32) * 5/9 + 273.15
    print(f"THE TEMPERATURE IN KELVIN IS {kelvin}")

if choice == "6":
    kelvin = float(input("Enter temperature in Kelvin: "))
    fahrenheit = (kelvin - 273.15) * 9/5 + 32
    print(f"THE TEMPERATURE IN FARENHEIT IS {fahrenheit}")

if choice not in ["1", "2", "3", "4", "5", "6"]:
    print("Invalid choice. Please enter a number between 1-6.")