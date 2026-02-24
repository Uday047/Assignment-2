# Prime Number Checker

# -------- Part 1 --------
n = int(input("Enter a number: "))

if n <= 1:
    print(n, "is not a prime number")

elif n == 2:
    print("2 is a prime number")

else:
    prime = True
    for i in range(2, n):
        if n % i == 0:
            prime = False
            break

    if prime:
        print(n, "is a PRIME number")
    else:
        print(n, "is NOT a prime number")


# -------- Part 2 --------
start_range = int(input("\nEnter start range: "))
end_range = int(input("Enter end range: "))

print("Prime numbers:", end=" ")

for n in range(start_range, end_range + 1):
    if n > 1:
        is_a_prime = True
        for i in range(2, n):
            if n % i == 0:
                is_prime = False
                break
        if is_a_prime:
            print(n, end=" ")