# Movie Ticket Pricing System

age = int(input("Please Enter your age: "))
day = input("Please Enter day of week: ").lower()
tickets = int(input("Please Enter the number of tickets: "))

# ticket pricing  based on age
if age < 3:
    price = 0
    Category = "FREE"
elif age <= 12:
    price = 150
    Category = "CHILD"
elif age <= 59:
    price = 300
    Category = "ADULT"  
else:
    price = 200
    Category = "SENIOR" 

base_price = price * tickets

# Day-based discount
if day in ["friday", "saturday", "sunday"]:
    discount = base_price * 0.20
else:
    discount = 0

final_price = base_price - discount

# Output
print("CATEGORY = " , Category)
print("Base price per ticket: ₹", price)
print("Total before discount: ₹", base_price)
print("Discount: ₹", discount)
print("Final amount: ₹", final_price)