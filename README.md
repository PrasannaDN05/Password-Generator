# Password-Generator
# 🔐 Secure Password Generator (Python)

A simple, secure password generator using Python's `secrets` module.  
Generates cryptographically secure passwords with options for length, character sets, ambiguous-character exclusion, saving to a file, and copying to clipboard.

---

## 🧰 Libraries Used

- **Built-in (no install required)**
  - `secrets` — cryptographically secure random generator (used to build passwords).
  - `string`, `argparse`, `sys`, `secrets`, `os` — standard library.

- **Optional**
  - `pyperclip` — copy generated password to clipboard.
    - Install: `pip install pyperclip`

---

## ▶️ Quick examples

Generate a single 16-character password (default):
```bash
python password_generator.py
