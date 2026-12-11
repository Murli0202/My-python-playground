import os
import random

# Set GUESS_SECRET=42 in the environment to pin the number (useful for testing).
pinned = os.environ.get("GUESS_SECRET")
secret = int(pinned) if pinned else random.randint(1, 100)

print("I'm thinking of a number between 1 and 100.")

tries = 0
while True:
    text = input("your guess: ")
    if not text.isdigit():
        print("please type a whole number")
        continue

    guess = int(text)
    tries += 1

    if guess == secret:
        print(f"correct! it was {secret}")
        print(f"you got it in {tries} tries")
        break
    elif guess < secret:
        print("too low")
    else:
        print("too high")
