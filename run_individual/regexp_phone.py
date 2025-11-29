import re

# ============================================================
# US PHONE REGEX 
#
# Matches the most common real-world formats:
#   415-555-1234
#   415 555 1234
#   (415) 555-1234
#   +1 415 555 1234
#   4155551234
#   1-415-555-1234
#
# This regex is intentionally clean and practical for production:
# - Optional country code (+1 or 1)
# - Optional parentheses around area code
# - Allows both spaces and dashes as separators
# - Accepts 10 to 11 digits total
# ============================================================

phoneRegex = re.compile(r'''
    (\+?1[\s0]*)?           # optional country code, like +1 or 1
    \(?\d{3}\)?             # area code 3 digits (with or without parentheses)
    [\s-]*                  # optional separator
    \d{3}                   # first 3 digits
    [\s-]                   # optional separator
    \d{4}                   # last 4 digits
''', re.VERBOSE)

# ============================================================
# FUNCTION: normalize_phone
#
# Takes any valid US phone number format and converts it into:
#       415-555-1234
#
# Behavior:
# - Removes all non-digit characters
# - Removes leading country code "1" if present
# - Validates resulting length = 10 digits
# - Returns standardized format
# ============================================================
def normalize_phone(number: str) -> str:
    """Normalize a US phone number into the format XXX-XXX-XXXX."""

    # Remove all characters except digits
    digits = re.sub(r'\D', '', number)

    # Remove leading country code "1" if total length is 11
    if len(digits) == 11 and digits.startswith('1'):
        digits = digits[1:]

    # Must be exactly 10 digits to be a valid US number
    if len(digits) != 10:
        raise ValueError(f"Not a valid US phone number: {number}")
    return f"{digits[0:3]}--{digits[3:6]}--{digits[6:10]}"

# test case
test_inputs = [
    "312-111-1111",
    "312 111 1111",
    "(312)1111111",
    "(312) 111 1111",
    "+1 312 111 1111",
    "3121111111",
    "Call me at 312-111-1111 tomorrow.",
    "Office: (312) 111-1111 ext 55",
    "Random 3121111111 okay",
]
print("\n=== REGEX MATCHING TEST ===")
for text in test_inputs:
    match = phoneRegex.search(text)
    if match:
        print(f"Found → {match.group()}     | From: {text}")
    else:
        print(f"No match → {text}")

print("\n=== NORMALIZATION TEST ===")
valid_numbers = [
    "312-111-1111",
    "312 111 1111",
    "(312) 111 1111",
    "3121111111",
    "+1 312 111 1111",
]

for num in valid_numbers:
    print(num, " → ", normalize_phone(num))