# Grade Calculator

# Input marks
Maths = float(input("Enter mars of Maths: "))
English = float(input("Enter marks of English: "))
Science = float(input("Enter marks of Science: "))
kannada= float(input("Enter marks of Kannada: "))
Social = float(input("Enter marks of Social: "))

# Total and percentage
Total = Maths  + English +Science + kannada + Social
Percentage =Total / 5

# Grade calculation
if Percentage >= 90:
    Grade = "A+ (Distinction)"
elif Percentage >= 80:
    Grade = "A (First Class)"
elif Percentage >= 70:
    Grade = "B (Second Class)"
elif Percentage >= 60:
    Grade = "C (Average)"
elif Percentage >= 50:
    Grade = "D (Pass)"
else:
    Grade = "F (Fail)"

# Pass/Fail condition
if  Maths>= 40 and English >= 40 and Science>= 40 and kannada>= 40 and Social >= 40:
    result = "Pass"
else:
    result = "Fail"

# Output
print("\n=== RESULT ===")
print("Subject 1:",  Maths)
print("Subject 2:", English)
print("Subject 3:", Science)
print("Subject 4:", kannada)
print("Subject 5:", Social)
print("Total Marks:", Total, "/ 500")
print("Percentage:", Percentage, "%")
print("Grade:", Grade)
print("Final Result:", result)