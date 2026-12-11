import random

choices = ["rock", "paper", "scissors"]
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

print("Rock-Paper-Scissors (type 'q' to quit)")

while True:
    you = input("your move (rock/paper/scissors): ").strip().lower()

    if you == "q":
        print("bye!")
        break

    if you not in choices:
        print("invalid move — type rock, paper or scissors")
        continue

    computer = random.choice(choices)
    print(f"you: {you}  |  computer: {computer}")

    if you == computer:
        print("tie!")
    elif beats[you] == computer:
        print("you win! 🎉")
    else:
        print("you lose")

    again = input("play again? (y/n): ").strip().lower()
    if again != "y":
        print("bye!")
        break
