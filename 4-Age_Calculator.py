# Age Calculator (Basic Version)

from datetime import datetime

born_year = int(input("Please Enter your birth year: ")) # variable to take and store the birth year as a input
present_year = datetime.now().year # variable to store present year

your_age = present_year - born_year 

print("\nCurrent age:", your_age)
print("Age in months:", your_age * 12)
print("Age in days (approx):", your_age * 365)
print("Age in hours:", your_age * 365 * 24)
print("Age in minutes:", your_age * 365 * 24 * 60)
print("Years until 100:", 100 - your_age)