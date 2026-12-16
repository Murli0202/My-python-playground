#!/usr/bin/env python3
"""Count words in a text — punctuation around words is ignored.

Example:
    python3 words.py
    paste a sentence or paragraph:  hello, hello. goodbye!
    -> words: 3 / unique words: 2 / most common: "hello" (x2)
"""

text = input("paste a sentence or paragraph: ")
words = [w.strip(".,!?;:'\"()") for w in text.lower().split()]
words = [w for w in words if w]

print(f"words:      {len(words)}")
print(f"characters: {len(text.strip())}")

if words:
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    most_word, most_n = max(counts.items(), key=lambda item: item[1])
    print(f"unique words: {len(counts)}")
    print(f'most common: "{most_word}" (x{most_n})')

target = input("which word should I count? ").strip().lower().strip(".,!?;:'\"()")
print(f"'{target}' appears {words.count(target)} times")
