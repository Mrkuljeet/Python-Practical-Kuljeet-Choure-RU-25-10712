# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor

"""Analyzes a paragraph using string slicing and built-in string methods,
masks sensitive tokens, and audits a candidate password against 5 rules."""

PUNCTUATION = ".,!?;:\"'()[]{}"


def count_sentences(text: str) -> int:
    """Count sentences terminated by '.', '!', or '?' (ignoring internal dots like emails)."""
    words = text.split()
    if not words:
        return 0
    terminators = sum(1 for w in words if w.rstrip("\"' )]}").endswith((".", "!", "?")))
    return terminators if terminators > 0 else 1


def analyze_characters(text: str) -> dict[str, int]:
    """Classify each character into uppercase, lowercase, digits, spaces, or symbols."""
    stats = {
        "uppercase": 0,
        "lowercase": 0,
        "digits": 0,
        "spaces": 0,
        "symbols": 0,
    }
    for ch in text:
        if ch.isupper():
            stats["uppercase"] += 1
        elif ch.islower():
            stats["lowercase"] += 1
        elif ch.isdigit():
            stats["digits"] += 1
        elif ch.isspace():
            stats["spaces"] += 1
        else:
            stats["symbols"] += 1
    return stats


def mask_sensitive_token(token: str) -> str:
    """Mask email addresses or phone-like numbers using string slicing."""
    leading = ""
    trailing = ""
    core = token

    while core and core[0] in PUNCTUATION:
        leading += core[0]
        core = core[1:]
    while core and core[-1] in PUNCTUATION:
        trailing = core[-1] + trailing
        core = core[:-1]

    if "@" in core and "." in core.split("@", 1)[1]:
        local, domain = core.split("@", 1)
        if len(local) <= 2:
            masked_local = local[0] + "*" * max(1, len(local) - 1)
        else:
            masked_local = local[0] + ("*" * (len(local) - 2)) + local[-1]
        return f"{leading}{masked_local}@{domain}{trailing}"

    digits_only = "".join(ch for ch in core if ch.isdigit())
    if len(digits_only) >= 7 and all(ch.isdigit() or ch in "+-()" for ch in core):
        if len(core) > 4:
            masked_phone = ("*" * (len(core) - 4)) + core[-4:]
        else:
            masked_phone = "*" * len(core)
        return f"{leading}{masked_phone}{trailing}"

    return token


def analyze_paragraph(paragraph: str) -> None:
    """Generate and print the full text forensics report."""
    raw_words = paragraph.split()
    cleaned_words = [w.strip(PUNCTUATION) for w in raw_words if w.strip(PUNCTUATION)]

    palindrome_words: list[str] = []
    reversed_words: list[str] = []
    for word in cleaned_words:
        reversed_form = word[::-1]
        reversed_words.append(reversed_form)
        if len(word) >= 2 and word.lower() == reversed_form.lower():
            palindrome_words.append(word)

    char_stats = analyze_characters(paragraph)
    masked_tokens = [mask_sensitive_token(token) for token in raw_words]
    masked_paragraph = " ".join(masked_tokens)
    preview_snippet = (
        masked_paragraph[:60] + "..."
        if len(masked_paragraph) > 60
        else masked_paragraph
    )

    print("\n" + "=" * 60)
    print("               TEXT FORENSICS REPORT")
    print("=" * 60)
    print(f"Total Characters : {len(paragraph)}")
    print(f"Word Count       : {len(cleaned_words)}")
    print(f"Sentence Count   : {count_sentences(paragraph)}")
    print("\nCharacter Breakdown:")
    print(f"  Uppercase      : {char_stats['uppercase']}")
    print(f"  Lowercase      : {char_stats['lowercase']}")
    print(f"  Digits         : {char_stats['digits']}")
    print(f"  Spaces         : {char_stats['spaces']}")
    print(f"  Special Symbols: {char_stats['symbols']}")
    print(f"\nPalindrome Words : {palindrome_words if palindrome_words else 'None detected'}")
    print(f"Reversed Words   : {' '.join(reversed_words)}")
    print(f"\nMasked Output    : {masked_paragraph}")
    print(f"Masked Preview   : {preview_snippet}")


def audit_password(password: str) -> None:
    """Evaluate password against 5 security rules and print strength score."""
    has_min_length = len(password) >= 10
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_mixed_case = has_upper and has_lower
    has_digit = any(ch.isdigit() for ch in password)
    has_symbol = any(not ch.isalnum() and not ch.isspace() for ch in password)
    has_no_spaces = not any(ch.isspace() for ch in password)

    rules = [
        ("Length >= 10 characters", has_min_length),
        ("Contains mixed case (upper & lower)", has_mixed_case),
        ("Contains at least one digit", has_digit),
        ("Contains at least one special symbol", has_symbol),
        ("Contains no whitespace characters", has_no_spaces),
    ]

    score = sum(1 for _, passed in rules if passed)
    if score == 5:
        rating = "Very Strong"
    elif score == 4:
        rating = "Strong"
    elif score == 3:
        rating = "Moderate"
    else:
        rating = "Weak"

    masked_pwd = (
        password[0] + ("*" * (len(password) - 2)) + password[-1]
        if len(password) > 2
        else "*" * len(password)
    )

    print("\n" + "=" * 60)
    print("            PASSWORD POLICY AUDIT REPORT")
    print("=" * 60)
    print(f"Candidate Password (masked): {masked_pwd}")
    for idx, (description, passed) in enumerate(rules, start=1):
        status = "PASS" if passed else "FAIL"
        print(f"  Rule {idx}: [{status}] {description}")
    print(f"\nStrength Score: {score}/5 ({rating})")
    print("=" * 60)


def main() -> None:
    """Prompt for paragraph and password, then print forensic and audit reports."""
    print("UNIT 1.2: TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    while True:
        paragraph = input("\nEnter a multi-word paragraph: ").strip()
        if paragraph:
            break
        print("Paragraph cannot be empty. Please try again.")

    while True:
        password = input("Enter a candidate password to audit: ")
        if password:
            break
        print("Password cannot be empty. Please try again.")

    analyze_paragraph(paragraph)
    audit_password(password)


if __name__ == "__main__":
    main()
