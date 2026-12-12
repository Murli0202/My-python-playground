import os
import random

# Set GUESS_SECRET=42 / GUESS_MAX=20 in the environment to pin them (useful for testing).
upper = 100
max_pinned = os.environ.get("GUESS_MAX")
if max_pinned is not None:
    try:
        upper = int(max_pinned)
    except ValueError:
        raise SystemExit("GUESS_MAX must be a whole number")
    if upper < 2:
        raise SystemExit("GUESS_MAX must be at least 2")

pinned = os.environ.get("GUESS_SECRET")
secret = int(pinned) if pinned else random.randint(1, upper)

print(f"I'm thinking of a number between 1 and {upper}.")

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
