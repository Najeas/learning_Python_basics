import random


def play_game():
    upper_limit = int(input("Select a range for a random number: "))
    number_to_guess = random.randint(1, upper_limit)
    attempts = 0

    while True:
        guess = int(input(f"Guess a number between 1 and {upper_limit}: "))
        attempts += 1

        if guess == number_to_guess:
            if attempts == 1:
                print("Incredible!")
            else:
                print(f"Correct! You guessed it in {attempts} tries.")
            break
        elif guess < number_to_guess:
            print("Too low!")
        else:
            print("Too high!")


while True:
    play_game()
    again = input("Do you want to play again? (Y/N): ").strip().lower()
    if again != 'y':
        print("Thanks for playing!")
        break
