import random
secret_number = random.randint(1, 10)

for i in range(5):
    first_guess = int(input("Enter your guess (the number is between 1 - 10 only): "))

    if first_guess == secret_number:
        print("You got the secret number!")
        break
    else:
        print("Wrong answer. try again")