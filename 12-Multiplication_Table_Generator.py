# Multiplication_Table_Generator

num = int(input("Enter your  number: "))
end = int(input("Enter the  range (end): "))

print("Multiplication Table of", num)

for i in range(1, end + 1):
    print(num, "multiply by ", i, "=", num*i)