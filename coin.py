import random
import sys

# Default: one flip. Use `-n 5` on the command line to flip 5 times.
flips = 1
args = sys.argv[1:]
if "-n" in args:
    i = args.index("-n")
    if i + 1 < len(args):
        flips = int(args[i + 1])

for _ in range(flips):
    print(random.choice(["heads", "tails"]))
