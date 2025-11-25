import secrets
import string
import argparse
import sys

# Optional clipboard support (not required)
try:
    import pyperclip
    PYPERCLIP_AVAILABLE = True
except Exception:
    PYPERCLIP_AVAILABLE = False

AMBIGUOUS_CHARS = {'l', 'I', '1', '0', 'O', 'o'}

def build_alphabet(use_lower=True, use_upper=True, use_digits=True, use_symbols=True, avoid_ambiguous=False):
    alphabet = ""
    if use_lower:
        alphabet += string.ascii_lowercase
    if use_upper:
        alphabet += string.ascii_uppercase
    if use_digits:
        alphabet += string.digits
    if use_symbols:
       
        alphabet += "@"
    if avoid_ambiguous:
        alphabet = ''.join(ch for ch in alphabet if ch not in AMBIGUOUS_CHARS)
    if not alphabet:
        raise ValueError("Alphabet empty: enable at least one character set.")
    return alphabet

def generate_password(length=16, **kwargs):
    alphabet = build_alphabet(**kwargs)
 
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def estimate_strength(password):

    score = 0
    n = len(password)
  
    if n >= 12:
        score += 20
    elif n >= 8:
        score += 12
    else:
        score += 5
   
    types = 0
    if any(c.islower() for c in password): types += 1
    if any(c.isupper() for c in password): types += 1
    if any(c.isdigit() for c in password): types += 1
    if any(not c.isalnum() for c in password): types += 1
    score += types * 15  
    score += max(0, min(100 - score, (n - 12) * 2))
 
    score = max(0, min(100, score))
    if score >= 40:
        label = "Strong"
    elif score >= 25:
        label = "Moderate"
    else:
        label = "Weak"
    return score, label

def main(argv=None):
    parser = argparse.ArgumentParser(description="Secure Password Generator")
    parser.add_argument("-l", "--length", type=int, default=16, help="Password length (default: 16)")
    parser.add_argument("--no-lower", action="store_true", help="Do NOT include lowercase letters")
    parser.add_argument("--no-upper", action="store_true", help="Do NOT include uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Do NOT include digits")
    parser.add_argument("--no-symbols", action="store_true", help="Do NOT include symbols")
    parser.add_argument("--avoid-ambiguous", action="store_true", help="Avoid ambiguous characters (0,O,1,l,I)")
    parser.add_argument("--count", type=int, default=1, help="Number of passwords to generate")
    parser.add_argument("--copy", action="store_true", help="Copy the last generated password to clipboard (requires pyperclip)")
    parser.add_argument("--save", type=str, default="", help="Save generated passwords to file (append). Example: --save out.txt")
    args = parser.parse_args(argv)

    opts = dict(
        use_lower = not args.no_lower,
        use_upper = not args.no_upper,
        use_digits = not args.no_digits,
        use_symbols = not args.no_symbols,
        avoid_ambiguous = args.avoid_ambiguous
    )

    try:
        results = []
        for i in range(args.count):
            pwd = generate_password(args.length, **opts)
            score, label = estimate_strength(pwd)
            results.append((pwd, score, label))
            print(f"[{i+1}] {pwd}   (Strength: {label} {score}%)")
       
        if args.save:
            try:
                with open(args.save, "a", encoding="utf-8") as f:
                    for pwd, score, label in results:
                        f.write(f"{pwd},{score},{label}\n")
                print(f"✅ Saved {len(results)} passwords to {args.save}")
            except Exception as e:
                print("❌ Could not save to file:", e)
        # Copy if requested
        if args.copy:
            if not PYPERCLIP_AVAILABLE:
                print("❌ pyperclip not available. Install with: pip install pyperclip")
            else:
                pyperclip.copy(results[-1][0])
                print("✅ Last password copied to clipboard.")
    except ValueError as ve:
        print("❌", ve)
        sys.exit(1)
    except Exception as e:
        print("Unexpected error:", e)
        sys.exit(2)

if __name__ == "__main__":
    main()
