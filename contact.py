#!/usr/bin/env python3
"""Save and list simple contacts in contacts.json.

Example:
    python3 contact.py
    > add Alice 555-1234
    > list
    > find Alice
    > q
"""
import json
from pathlib import Path

FILE = Path(__file__).with_name("contacts.json")


def load():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return []


def save(contacts):
    FILE.write_text(json.dumps(contacts, indent=2))


def main():
    contacts = load()
    print("contact list (type 'q' to quit)")

    while True:
        line = input("> ").strip()
        if not line:
            continue

        cmd, _, rest = line.partition(" ")
        if cmd == "q":
            save(contacts)
            print("saved — bye!")
            break

        if cmd == "add":
            name, _, number = rest.partition(" ")
            if not name or not number:
                print("usage: add <name> <number>")
            else:
                contacts.append({"name": name, "number": number})
                print(f"added: {name}")

        elif cmd == "list":
            if not contacts:
                print("no contacts yet")
            for i, contact in enumerate(contacts, 1):
                print(f"{i}. {contact['name']} — {contact['number']}")

        elif cmd == "find":
            matches = [c for c in contacts if rest.lower() in c["name"].lower()]
            if not rest:
                print("usage: find <name>")
            elif not matches:
                print("no matching contacts")
            else:
                for contact in matches:
                    print(f"{contact['name']} — {contact['number']}")

        elif cmd == "drop":
            try:
                i = int(rest)
                if not 1 <= i <= len(contacts):
                    raise ValueError
                print(f"dropped: {contacts.pop(i - 1)['name']}")
            except ValueError:
                print("usage: drop <contact number>")
        else:
            print("unknown command — try: add, list, find, drop, q")


if __name__ == "__main__":
    main()
