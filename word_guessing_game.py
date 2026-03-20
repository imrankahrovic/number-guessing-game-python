import random

print("Welcome to number guessing game")
print("Try to guess a number")
print("Enter you'ar range")
high = int(input("high end: "))
low = int(input("low range: "))

number = random.randint(low, high)

tries = 0 # Number of tries
max_tries = 7

while tries < max_tries:
    guess = int(input("Take a guess: "))
    if guess < number:
        print("Too low")
    elif guess > number:
        print("Too high")
    elif guess == number:
        print(f"You guessed the number, number is {number}")
        break
    tries += 1

if tries == max_tries:
    print("You don't have any more tries")