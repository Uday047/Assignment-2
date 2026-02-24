# Sum and Average Calculator

counter = int(input("how many numbers ? "))

total = 0
max = None
min = None

for i in range(1, counter + 1):
    number = float(input(f"Enter number {i}: "))
    
    total += number
    
    if max is None or number > max:
        max = number
        
    if min is None or number < min:
        min = number

avg = total / counter

print("Sum:", total)
print("Average:", avg)
print("Maximum:", max)
print("Minimum:", min)