import re

# ============================================================
# EMAIL REGEX
#
# Matches common real-world email formats, such as:
#   john.doe@example.com
#   user+tag@sub.domain.co.uk
#   A_B-123@my-company.io
#
# This is NOT a fully RFC-compliant monster regex on purpose.
# It's practical, readable, and good enough for most web apps.
# ============================================================

emailRegex = re.compile(r'''
    [a-zA-Z0-9_.+-]+      # local part: letters, digits, underscore, dot, plus, hyphen
    @                     # at symbol
    [a-zA-Z0-9-]+         # domain name (first part)
    (?:\.[a-zA-Z0-9-]+)+  # one or more dot-separated parts (TLD, subdomains, etc.)
''', re.VERBOSE)


# ============================================================
# FUNCTION: normalize_email
#
# Basic normalization for emails:
#   - strip surrounding spaces
#   - convert to lowercase (common in practice)
#   - optionally you can add provider-specific rules later (e.g. Gmail dots)
#
# NOTE:
#   Technically the local part (before @) can be case-sensitive,
#   but in almost all real-world systems we treat email as case-insensitive.
# ============================================================

def normalize_email(email: str) -> str:
    """Normalize an email string: trim spaces and lowercase it."""
    email = email.strip()
    email = email.lower()
    return email


# ============================================================
# TEST CASES
# Demonstration of:
#   1) email regex matching in text
#   2) email normalization
# ============================================================

test_texts = [
    "Contact me at john.doe@example.com for details.",
    "Backup email: USER+test@sub.domain.co.uk",
    "Invalid? maybe@not_a_domain",
    "Edge: a@b.co",
    "Another:   Mixed.Case+Tag@My-Company.IO   ",
    "Random text without email",
]

print("\n=== EMAIL REGEX MATCHING TEST ===")
for text in test_texts:
    matches = emailRegex.findall(text)
    if matches:
        print(f"From: {text}")
        for m in matches:
            print(f"  → Found: {m}")
    else:
        print(f"No email found → {text}")

print("\n=== EMAIL NORMALIZATION TEST ===")
emails_to_normalize = [
    " John.Doe@Example.COM ",
    "USER+Tag@Sub.Domain.Co.UK ",
    "   mixed.CASE_123@My-Company.IO",
]

for e in emails_to_normalize:
    print(f"Original: [{e}]  →  Normalized: [{normalize_email(e)}]")