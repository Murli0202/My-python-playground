#!/usr/bin/env python3
"""Convert a temperature between Celsius (c), Fahrenheit (f) and Kelvin (k).

Examples:
    python3 temp.py 100 c f   # -> 212.0 F
    python3 temp.py 25 c k    # -> 298.15 K
    python3 temp.py 0 k f     # -> -459.4 F
"""
import sys

# convert FROM the given unit TO celsius
TO_C = {
    "c": lambda v: v,
    "f": lambda v: (v - 32) * 5 / 9,
    "k": lambda v: v - 273.15,
}

# convert FROM celsius TO the given unit
FROM_C = {
    "c": lambda v: v,
    "f": lambda v: v * 9 / 5 + 32,
    "k": lambda v: v + 273.15,
}


def main(argv):
    if len(argv) != 4:
        raise SystemExit("usage: temp.py <value> <from> <to>   (units: c, f, k)")
    try:
        value = float(argv[1])
    except ValueError:
        raise SystemExit("that doesn't look like a number")
    src, dst = argv[2].lower(), argv[3].lower()
    if src not in TO_C or dst not in FROM_C:
        raise SystemExit("unknown unit — use c, f or k")
    celsius = TO_C[src](value)
    if celsius < -273.15:
        raise SystemExit("that's below absolute zero — not possible")
    result = FROM_C[dst](celsius)
    text = f"{result:.1f}" if result == int(result) else f"{result:g}"
    print(f"{text} {dst.upper()}")


if __name__ == "__main__":
    main(sys.argv)
