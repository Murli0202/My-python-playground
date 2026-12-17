#!/usr/bin/env python3
"""Ask a few simple quiz questions."""

questions = [
    ("What is 5 + 7?", "12"),
    ("What language is this program written in?", "python"),
    ("What is the opposite of hot?", "cold"),
]

score = 0
for question, answer in questions:
    response = input(question + " ").strip().lower()
    if response == answer:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong — the answer is {answer}.")

print(f"You scored {score} out of {len(questions)}.")
