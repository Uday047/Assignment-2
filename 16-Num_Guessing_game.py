# Number Guessing Game 

import random

num = random.randint(1, 100)
no_of_attempts = 7

print("Guess the number between 1 and 100")
print("You have 7 attempts.")

for i in range(1, 8):
    guess_num = int(input("Enter your guess: "))

    if guess_num == num:
        print("Correct! You guessed it in", i, "attempt(s).")
        break

    elif guess_num < num:
        print("Too low.")
    else:
        print("Too high.")

    print("Attempts remaining:", no_of_attempts - i)

else:
    print("You failed. The number was:", num)