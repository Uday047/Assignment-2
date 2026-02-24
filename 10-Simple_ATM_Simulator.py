# Simple ATM Simulator

Amount_balance = 10000

while True:
    print("1. Check your Balance")
    print("2.Make a  Deposit")
    print("3.Make a Withdraw")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Current balance: ₹", Amount_balance)

    elif choice == "2":
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            Amount_balance += amount
            print("Deposit successful!")
            print("New balance: ₹", Amount_balance)
        else:
            print("Invalid amount.")

    elif choice == "3":
        amount = float(input("Enter amount for withdraw: "))
        if amount > 0:
            if Amount_balance - amount < 500:
                print("Insufficient balance. Minimum ₹500 must remain.")
            else:
                Amount_balance -= amount
                print("Withdrawal successfully completed")
                print("New balance: ₹",Amount_balance)
        else:
            print("Invalid amount.")

    elif choice == "4":
        print("Thank you for using our ATM.")
        break

    else:
        print("Invalid choice. Please enter a valid choice.")