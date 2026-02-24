# Calculator using Functions

def addition(x, y):
    return x + y

def subtraction(x, y):
    return x - y

def multiplication(x, y):
    return x * y

def division(x, y):
    if y == 0:
        return "Error: Division by zero not allowed"
    return x / y

def modulus(x , y):
    if y == 0:
        return "Error: Modulus by zero not allowed"
    return x % y

def power(x , y):
    return x ** y


def calculator():
    while True:
        print("\n=== CALCULATOR ===")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. Exit")

        Operation = input("Enter choice (1-7): ")

        if Operation == "7":
            print("Exiting calculator.")
            break

        if  Operation in ["1", "2", "3", "4", "5", "6"]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if Operation == "1":
                result = addition(num1, num2)   # addition 
            elif Operation == "2":
                result = subtraction(num1, num2) # substraction
            elif Operation == "3":
                result = multiplication(num1, num2) # multiplication
            elif Operation == "4":
                result = division(num1, num2) # division
            elif Operation == "5":
                result = modulus(num1, num2) # modulus
            elif Operation == "6":
                result = power(num1, num2) # power 

            print("Result:", result)

        else:
            print("Invalid Operation , Please select the correct operation")


# Call main function
calculator()