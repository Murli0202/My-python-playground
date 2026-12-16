#!/usr/bin/env python3
"""Wort-Tool — gib ein Wort ein und erfahre Dinge über es.

Beispiel:
    python3 word.py
    Gib ein Wort ein: Level
    -> Das Wort hat 5 Zeichen. / Verkehrt herum: lev eL ...
"""

print("Gib ein Wort ein")
word = input(":")

vowels = set("aeiouäöü")
vokal_anzahl = sum(1 for buchstabe in word.lower() if buchstabe in vowels)

print(f"Das Wort hat {len(word)} Zeichen.")
print(f"Verkehrt herum: {word[::-1]}")
print(f"{vokal_anzahl} Vokale")
if word == word[::-1]:
    print("Das ist ein Palindrom!")
else:
    print("Kein Palindrom.")
