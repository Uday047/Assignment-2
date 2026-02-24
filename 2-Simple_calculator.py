number_1 = float(input("enter number 1"))
number_2 = float(input("enter number 2"))

print("Select the operation you wanna perform")
print("1 - ADDITION")
print("2 - SUBSTRACTION")
print("3 - MULTIPLICATION")
print("4 - DIVISION")
print("5 - MODULUS")
print("6 - POWER")

opeartion = input("choose your operation [1 or 2 or 3 or 4 or 5 or 6] =")
if opeartion == "1":
    answer = number_1+number_2
    print("answer = " , answer)
elif opeartion == "2":
    answer = number_1 - number_2
    print("answer = " , answer)
elif opeartion == "3":
    answer = number_1*number_2
    print("answer = " , answer)
elif opeartion == "4":
    if number_2 == 0:
        print("invalid input, division by zero is not possible")
    else:
        answer = number_1/number_2
        print("answer = " , answer)
elif opeartion == "5":
    if number_2 == 0:
        print("invalid input, mod by zero is not possible")
    else:
        answer = number_1%number_2
        print("answer = " , answer)

elif opeartion == "6":
    answer = number_1**number_2
    print("answer = " , answer)

else:
    print("wrong operation , please choose the correct  operation")