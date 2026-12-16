#!/usr/bin/env python3
"""Kleiner Rechner — zwei Zahlen und ein Rechenzeichen.

Beispiel:
    python3 calc.py
    Gib eine Zahl ein: 4
    Gib eine zweite Zahl ein: 4
    Gib ein Rechenzeichen ein: *
    -> 16
"""


def frage(prompt):
    """Fragt, bis eine gültige Zahl eingegeben wird."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Bitte gib eine Zahl ein.")
        except EOFError:
            raise SystemExit("bye!")


def formatiere(wert):
    """16.0 wird zu 16, 16.5 bleibt 16.5."""
    if wert == int(wert):
        return str(int(wert))
    return str(wert)


a = frage("Gib eine Zahl ein: ")
b = frage("Gib eine zweite Zahl ein: ")
zeichen = input("Gib ein Rechenzeichen ein: ")

if zeichen == "+":
    print(formatiere(a + b))
elif zeichen == "-":
    print(formatiere(a - b))
elif zeichen == "*":
    print(formatiere(a * b))
elif zeichen == "/":
    if b == 0:
        print("Division durch null ist nicht erlaubt.")
    else:
        print(formatiere(a / b))
else:
    print("Ungültiges Rechenzeichen")
