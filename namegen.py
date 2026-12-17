#!/usr/bin/env python3
"""Generate a random fantasy name."""
import random

starts = ["Al", "Ber", "Cel", "Dor", "El", "Fen", "Gor", "Hel", "Iri", "Kai"]
ends = ["dor", "wen", "mir", "lyn", "ric", "ara", "ion", "bel", "the", "wyn"]

print(random.choice(starts) + random.choice(ends))
