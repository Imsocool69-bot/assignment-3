import random

target_number = random.randint(1, 10)
print("I'm thinking of a number between 1 and 10. Try to guess it!")

while True:
    try:
        guess = int(input("Your guess: "))
        if guess < target_number:
            print("Too low")
        elif guess > target_number:
            print("Too high")
        else:
            print("Correct")
            break
    except ValueError:
        print("Please enter a valid integer.")