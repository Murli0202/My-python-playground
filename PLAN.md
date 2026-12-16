# PLAN — 5 new programs + updates to old ones

> Handoff document: implement this plan file by file, in order.
> One file per commit, commit message like `add caesar.py` / `update calc.py`.
> After finishing a task, delete its checkbox below.

## Ground rules (apply to every task)

- Python 3, **standard library only** — no new dependencies.
- Each program is a **single self-contained file** in the repo root.
- Never let `input()` raise a traceback: wrap conversions in `try/except` and print a friendly lowercase message (style: `tip.py`, `guess.py`), then re-ask or exit with `raise SystemExit("...")`.
- Start each file with a short module docstring + usage examples (style: `password_gen.py`).
- New programs: **English** prompts, lowercase casual tone (style: `rps.py`, `age.py`).
- `calc.py` and `word.py` are kept in **German** (they're the original first scripts) — keep their language when updating.
- Verify by actually running the program with at least one good and one bad input. No test framework needed.
- Keep files small and readable: ~20–80 lines, no classes needed, functions are fine.

---

## Part A — five new programs

### 1. `caesar.py` — Caesar cipher  `[x]`
Encrypt/decrypt text with a letter shift. Numbers and non-letters pass through unchanged.

- CLI: `caesar.py [shift] [text...]` — shift defaults to `3`; with `-d`, shift backwards (decrypt).
  - `python3 caesar.py 7 "hello world"` → `olssv hvizw`
  - `python3 caesar.py 7 -d "olssv hvizw"` → `hello world`
- Shifts work modulo 26; negative and >26 shifts must work.
- If no text is given on the command line, read one line from `input("text: ")`.
- Acceptance: encrypt then decrypt round-trips to the original; `z` wraps to `a` and vice versa.

### 2. `fib.py` — Fibonacci numbers  `[x]`
- CLI: `fib.py [n]` with `n` defaulting to `10`.
  - prints the first `n` Fibonacci numbers, one per line (start `1, 1, 2, 3, ...`).
  - `fib.py -n 5` → last five of the list. (Nice to have, optional.)
- Iterative only (no recursion blowup), must handle `n = 0` (print nothing) and `n < 0` (friendly error).
- Acceptance: `fib.py 8` prints `1 1 2 3 5 8 13 21`.

### 3. `todo.py` — tiny todo list  `[x]`
Persist tasks in `todos.json` next to the script (JSON list of `{"text": ..., "done": false}`).

- Interactive loop, prompt `> `:
  - `add buy milk` — append task
  - `list` — numbered list, `[x]` for done, `[x]` for open
  - `done 2` — mark task 2 done
  - `drop 2` — remove task 2
  - `q` — quit (saves)
- First run with no file: print `no tasks yet — add one with: add <text>` on `list`.
- Bad numbers / unknown commands → friendly message, loop continues.
- `todos.json` must be added to `.gitignore`.
- Acceptance: add → list → done → drop → restart script → state survived.

### 4. `temp.py` — temperature converter  `[x]`
- CLI: `temp.py <value> <from> <to>` with units `c`/`f`/`k` (any case).
  - `python3 temp.py 100 c f` → `212.0 F`
  - `python3 temp.py 0 k f` → `-459.4 F`
- Invalid unit, missing args, or impossible value (e.g. `-10 k`) → friendly `SystemExit` message, no traceback.
- Keep it to ~25 lines: a small `dict` of converter functions is fine.
- Acceptance: `100 c f` = 212, `25 c k` = 298.15.

### 5. `prime.py` — prime checker  `[x]`
- CLI:
  - `prime.py 97` → `97 is prime`
  - `prime.py 100` → `100 is not prime (100 = 4 x 25)` — print one factor pair when not prime
  - `prime.py --below 50` → list all primes below 50, comma-separated (use the Sieve of Eratosthenes)
- Numbers < 2, negatives, non-numeric input → friendly error.
- Trial division for the single-number check is fine (no big-number performance worries).
- Acceptance: `prime.py 2` → prime; `prime.py 9` → not prime, `9 = 3 x 3`.

---

## Part B — update the old programs

### `calc.py` (German — keep it German)  `[x]`
Currently: crashes on non-numeric input, ints only, divide-by-zero unhandled.
- Wrap input in `try/except ValueError` → print `Bitte gib eine Zahl ein.` and re-ask (max: just re-ask in a `while` loop or a helper function).
- Switch `int` → `float`, print without trailing `.0` when the result is whole (e.g. `4 + 4` → `8`, not `8.0`).
- Handle division by zero: `Division durch null ist nicht erlaubt.`
- Keep the same four operations and the `Ungültiges Rechenzeichen` message.

### `tip.py`  `[x]`
Currently: crashes on bad input, `people` is a float (weird for people).
- Validate all three inputs (`try/except ValueError` → friendly message, re-ask).
- `people` → `int`, must be ≥ 1.
- Reject negative bill and tip %: `bill must be 0 or more`.
- Output format stays the same.

### `coin.py`  `[x]`
- Replace the manual `sys.argv` parsing with `argparse` (`-n` default 1, `type=int`, validate `n ≥ 1` via `ap.error`).
- Add a summary line when `n > 1`: `heads: 3, tails: 2`.

### `guess.py`  `[x]`
- Add a `GUESS_MAX` env var (like `GUESS_SECRET`) to change the upper bound, print it in the intro line. Validate it's an int ≥ 2, else exit with a friendly message.
- Ignore anything, otherwise: it's fine as-is — don't touch working logic.

### `number.py`  `[x]`
Currently: a stub ("type 67"). Rebuild as a **number explorer**:
- Ask for one integer, then print:
  - odd/even
  - sum of its digits
  - reversed (e.g. `123` → `321`)
  - its square
- Handle non-integer input with a friendly message (English).

### `word.py` (German — keep it German)  `[x]`
Currently: a stub that just echoes the word. Rebuild as a **word tool** (German prompts, English is fine for the feature words):
- Ask for one word, then print:
  - length: `Das Wort hat 5 Zeichen.`
  - reversed: `Verkehrt herum: ...`
  - vowel count (aeiou + äöü): `X Vokale`
  - palindrome check: `Das ist ein Palindrom!` / `Kein Palindrom.`

### `words.py`  `[x]`
- Strip punctuation when counting words (e.g. `"hello,"` should match `hello`) — `str.translate` or `strip` on each word is enough.
- Add: `unique words: N` and `most common: "word" (x3)`.
- Handle empty input and a target word that isn't found (print `0 times`, don't crash).

### `rps.py`  `[x]`
- Track score across rounds: `you: 2 | computer: 1 | ties: 0`.
- Print the score whenever the game ends (quit or `n` at "play again").
- Keep everything else identical.

### `age.py`  `[x]`
- Optional polish only: add an env var `AGE_TODAY=YYYY-MM-DD` (like `guess.py`'s pattern) to pin "today" for testing. Everything else stays.

### `password_gen.py`  `[x]`
- Already solid — **no changes required**. Skip unless you find a bug.

### `README.md`  `[x]`
- Turn into a short list: one line per program + how to run it (e.g. `calc.py — Rechner (Gib zwei Zahlen + Operator ein)`).
- Keep the existing intro line and its tone (it's a personal playground, casual is fine).

---

## Definition of done

- [x] All 5 new programs exist, run, and pass their acceptance checks.
- [x] All update tasks above done, old behavior preserved where it was good.
- [x] `todos.json` (and no other runtime files) in `.gitignore`.
- [x] No file imports anything outside the standard library.
- [x] README updated, all checkboxes above ticked.
