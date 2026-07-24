# imports and global variables
import random

MAX_NUMBER = 10
MIN_NUMBER = 1
GUESS_COUNTS = 3

# generate random number
def generate_random_number():
    return random.randint(MIN_NUMBER, MAX_NUMBER)

# get user input as guess
def get_user_input():
    print(f"your number must be between {MIN_NUMBER} to {MAX_NUMBER}")
    while True:
        try:
            user_input = int(input("Enter your guess: "))
            while not MIN_NUMBER <= user_input <= MAX_NUMBER:
                user_input = int(input("Enter your guess: "))
        except ValueError:
            print("ERROR: Enter a valid number")
        else:
            return user_input
        
# check guessed number
def check_guessed_number(user_input, random_number):
    return user_input == random_number

# main function
def main():
    global GUESS_COUNTS
    random_number = generate_random_number()
    print(f"Random number is {random_number}")
    while GUESS_COUNTS > 0:
        user_input = get_user_input()
        if check_guessed_number(user_input, random_number):
            print("BINGO...")
            break
        GUESS_COUNTS -= 1
        print(f"Guesses remain: {GUESS_COUNTS}")
    else:
        print("You couldn't guess the number and ran out of guesses")
        
if __name__ == "__main__":
    main()
