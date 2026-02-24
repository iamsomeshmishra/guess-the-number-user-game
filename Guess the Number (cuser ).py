import random


def user_guess(number):
    random_number = random.randint(1, number)
    guess = 0
    while (guess != random_number):
        guess = int(input(f"Guess a number between 1 and {number}: "))
        if (guess < random_number):
            print("Sorry, guess again. Too low.")
        elif (guess > random_number):
            print("Sorry, guess again. Too high.")
    print(f"Yay, congrats. You have guessed the number {random_number} correctly!")


user_guess(11)