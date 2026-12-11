text = input("paste a sentence or paragraph: ")
words = text.lower().split()

print(f"words:      {len(words)}")
print(f"characters: {len(text.strip())}")

target = input("which word should I count? ").strip().lower()
print(f"'{target}' appears {words.count(target)} times")
