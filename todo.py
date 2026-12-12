#!/usr/bin/env python3
"""Tiny todo list — tasks are saved in todos.json next to this file.

Usage:
    python3 todo.py
    > add buy milk
    > list
    > done 1
    > drop 1
    > q
"""
import json
from pathlib import Path

FILE = Path(__file__).with_name("todos.json")


def load():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return []


def save(tasks):
    FILE.write_text(json.dumps(tasks, indent=2))


def as_number(text):
    try:
        return int(text)
    except ValueError:
        return None


def show_list(tasks):
    if not tasks:
        print("no tasks yet — add one with: add <text>")
        return
    for i, task in enumerate(tasks, 1):
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['text']}")


def main():
    tasks = load()
    print("todo list (type 'q' to quit)")

    while True:
        line = input("> ").strip()
        if not line:
            continue
        cmd, _, rest = line.partition(" ")

        if cmd == "q":
            save(tasks)
            print("saved — bye!")
            break

        if cmd == "add":
            if not rest:
                print("what should I add? e.g. add buy milk")
            else:
                tasks.append({"text": rest, "done": False})
                print(f"added: {rest}")

        elif cmd == "list":
            show_list(tasks)

        elif cmd in ("done", "drop"):
            i = as_number(rest)
            if i is None or not 1 <= i <= len(tasks):
                print("that number doesn't match any task")
                continue
            if cmd == "done":
                tasks[i - 1]["done"] = True
                print(f"done: {tasks[i - 1]['text']}")
            else:
                print(f"dropped: {tasks.pop(i - 1)['text']}")

        else:
            print("unknown command — try: add, list, done, drop, q")


if __name__ == "__main__":
    main()
