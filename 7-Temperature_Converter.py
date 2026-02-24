# Temperature Converter

while True:
    print("Temperature Converter")
    print("1.From  Celsius to Fahrenheit")
    print("2.From Fahrenheit to Celsius")
    print("3.From Celsius to Kelvin")
    print("4.From Kelvin to Celsius")
    print("5.From Fahrenheit to Kelvin")
    print("6.From Kelvin to Fahrenheit")
    print("7. Exit button")

    Options = input("Select your  option (1-7): ")

    if  Options== "1":
        Celsius = float(input("Enter temperature in Celsius: "))
        print("Result:", (Celsius * 9/5) + 32)

    elif  Options == "2":
        Fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        print("Result:", ( Fahrenheit- 32) * 5/9)

    elif  Options == "3":
        Celsius = float(input("Enter temperature in Celsius: "))
        print("Result:", Celsius + 273.15)

    elif  Options == "4":
        Kelvin = float(input("Enter temperature in Kelvin: "))
        print("Result:", Kelvin- 273.15)

    elif  Options== "5":
        Fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        print("Result:", (Fahrenheit- 32) * 5/9 + 273.15)

    elif  Options == "6":
        Kelvin = float(input("Enter temperature in Kelvin: "))
        print("Result:", (Kelvin - 273.15) * 9/5 + 32)

    elif  Options == "7":
        print("Exiting the Process.")
        break

    else:
        print("Invalid choice. Please select valid option.")