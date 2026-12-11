bill = float(input("bill amount: $"))
tip_pct = float(input("tip %: "))
people = float(input("number of people: "))

if people <= 0:
    raise SystemExit("number of people must be at least 1")

tip = bill * tip_pct / 100
total = bill + tip
share = total / people

print(f"tip:    ${tip:.2f}")
print(f"total:  ${total:.2f}")
print(f"each:   ${share:.2f}")
