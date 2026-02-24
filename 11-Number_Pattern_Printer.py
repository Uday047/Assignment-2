# Number Pattern Printer

print("Select your Pattern:")
print("1. Pattern 1")
print("2. Pattern 2")
print("3. Pattern 3")
print("4. Pattern 4")

your_choice = int(input("Enter your choice (1-4): "))
height  = int(input("Enter the  height: "))

print()

# Pattern = 1
if your_choice == 1:
    for i in range(1, height + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

# Pattern = 2
elif your_choice == 2:
    for i in range(1, height + 1):
        for j in range(i):
            print(i, end=" ")
        print()

# Pattern = 3
elif your_choice == 3:
    for i in range(height, 0, -1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()

# Pattern = 4
elif your_choice == 4:
    for i in range(1, height + 1):
        # Increasing part
        for j in range(1, i + 1):
            print(j, end="")
        # Decreasing part
        for j in range(i - 1, 0, -1):
            print(j, end="")
        print()

else:
    print("Invalid choice. Please enter a vaild choice")