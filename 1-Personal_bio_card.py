# Name = Uday Vivekanand Hosur
# Question 1 = : Personal Bio Card
# Displays personal information
name = "Uday Vivekanand Hosur"  # variabel to store name
age =  22 # variabel to store age
gender = "M" # variabel to store gender
Course = "BE"# variabel to store Course
Stream = "CSE" # variabel to store stream
Skills = "python ,java, HTML,CSS,JS,SQL" # variabel to store skills
Languages = "Kannada , English , Hindi" # variabel to store languages
Address = "Mudhol , Bagalkot" # variabel to store address 
hobbies = "Cricket , Drawing , Video games " # variabel to store hobbies
width = 45 
print("-" * width)
print("|" + " PERSONAL BIO CARD ".center(width-2) + "|")
print("-" * width)

print(f"| Name      : {name:<29}|")
print(f"| Age       : {age:<29}|")
print(f"| Gender    : {gender:<29}|")
print(f"| Course    : {Course:<29}|")
print(f"| Stream    : {Stream:<29}|")
print(f"| Skills    : {Skills:<29}|")
print(f"| Languages : {Languages:<29}|")
print(f"| Address   : {Address:<29}|")
print(f"| Hobbies   : {hobbies:<29}|")

print("-" * width)