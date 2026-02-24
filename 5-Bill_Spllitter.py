# Simple Bill Splitter

Total_Bill = float(input("Enter total bill: "))
No_of_People = int(input("Number of people: "))
Tax_percentage  = float(input("Tax percentage: "))
Tips_percentage = float(input("Tips percentage: "))

tax_amount = Total_Bill * Tax_percentage / 100
after__the_Tax =Total_Bill + tax_amount
tip_amount =after__the_Tax * Tips_percentage/ 100
Total = after__the_Tax + tip_amount

print("\n=== BILL BREAKDOWN ===")
print("Subtotal:", round(Total_Bill, 2))
print("Tax:", round(tax_amount, 2))
print("After tax:", round(after__the_Tax, 2))
print("Tips:", round(tip_amount, 2))
print("Total:", round(Total, 2))
print("Per person:", round(Total /No_of_People, 2))