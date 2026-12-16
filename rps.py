import random

choices = ["rock", "paper", "scissors"]
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

you_won = 0
computer_won = 0
ties = 0


def score_line():
    return f"you: {you_won} | computer: {computer_won} | ties: {ties}"


print("Rock-Paper-Scissors (type 'q' to quit)")

while True:
    you = input("your move (rock/paper/scissors): ").strip().lower()

    if you == "q":
        print(score_line())
        print("bye!")
        break

    if you not in choices:
        print("invalid move — type rock, paper or scissors")
        continue

    computer = random.choice(choices)
    print(f"you: {you}  |  computer: {computer}")

    if you == computer:
        ties += 1
        print("tie!")
    elif beats[you] == computer:
        you_won += 1
        print("you win! 🎉")
    else:
        computer_won += 1
        print("you lose")

    again = input("play again? (y/n): ").strip().lower()
    if again != "y":
        print(score_line())
        print("bye!")
        break
