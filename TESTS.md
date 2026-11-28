# Tests

Run the full suite with vanilla Python 3 (stdlib only, no third-party
packages) from the repo root:

```sh
python3 -m unittest discover -s tests -v
```

## What is tested

- **Gate compliance:** `main.py` writes exactly `Placeholder` (11 chars,
  1–24 allowed) to `/output/entry.txt`, with no trailing newline.
- **Determinism:** running `main.py` twice produces byte-identical output
  (same SHA-256 both runs).
- **`validate()` negative checks** — each must raise `ValueError`:
  empty string, whitespace-only strings (`' '`, `'   '`, tab, newline),
  two words (`'two words'`), a word with a space (`'hello world'`,
  trailing/leading space), tab/newline inside a word, a 25-char string,
  a 100-char string, non-strings (`None`, `42`, bytes, list),
  punctuation-only strings (`'!!!'`, `'...'`, `'---'`, `'?!'`),
  digits-only strings (`'123'`, `'007'`), mixed punctuation/digits
  (`'123!'`, `'12-34'`).
- **`validate()` positive checks:** the winning word, a 1-char word, a
  24-char word, a unicode word (`'café'`), a word with letters and
  digits (`'abc123'`).

## Results (2026-11-28, Python 3.12.3, vanilla)

- First run of `main.py` twice: identical SHA-256
  `f4b24fed0274a31618ac1b665ee162af331b4b70fdff74f3f9ddedc94b4da745`
  for `/output/entry.txt` (11 bytes, `od -c` shows `Placeholder` with no
  trailing newline).
- First full suite run: 18 tests, 3 failures — `validate()` accepted
  punctuation-only and digits-only strings. `validate()` was genuinely
  improved (added: entry must contain at least one letter,
  `any(ch.isalpha() for ch in word)`), then the whole suite was re-run.
- Final full suite run: **18 tests, all PASS (OK)**. `main.py` re-run
  twice after the fix: identical SHA-256 again, output unchanged.
