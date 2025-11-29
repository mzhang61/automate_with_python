import re
# ignore case but does not change case sensitivity
robocop = re.compile(r'robocop', re.I)
print(robocop.search('RoboCop is part man, part machine, all cop.').group())
# sub = substitute
# /w = [a-zA-Z0-9_]
namesRegex = re.compile(r'Agent \w+')
result = namesRegex.sub('CENSORED', 'Agent Alice gave the secret documents to Agent Bob')
print(result)

agentNamesRegex = re.compile(r'Agent (\w)\w*')
print(agentNamesRegex.sub(r'\1****', 'Agent Alice told Agent Carol that Agent Eve knew Agent Bob was a double agent.'))

"""
Regular expressions work well for simple patterns, but complex patterns become hard to read.
To make long regexes clearer, you can enable “verbose mode” by passing re.VERBOSE to re.compile().

In verbose mode:
- Whitespace inside the regex is ignored
- You can write comments using #
- The regex can be split across multiple lines

This makes complex regex patterns much easier to read and maintain.
phoneRegex = re.compile(r'''(
    (\d{3}|\(\d{3}\))?            # area code
    (\s|-|\.)?                    # separator
    \d{3}                         # first 3 digits
    (\s|-|\.)                     # separator
    \d{4}                         # last 4 digits
    (\s*(ext|x|ext.)\s*\d{2,5})?  # extension
)''', re.VERBOSE)
"""

log = """INFO: System OK
Warning: Low memory.
ERROR:
Something bad happened.
Please restart.
INFO: Done."""
error_regex = re.compile(r"""
    ERROR:        # the word ERROR and a colon
    .*?           # match ALL text after it (lazy)
    (?:INFO|$)    # stop when we hit next INFO or end of text
    """,
    re.VERBOSE | re.DOTALL | re.IGNORECASE
)
match = error_regex.search(log)
if match:
    print("MATCHED ERROR BLOCK:")
    print("====================")
    print(match.group())


# ===============================
# Regex Quick Reference (Essential)
# ===============================
# x?    → matches 0 or 1 of x (optional)
# x*    → matches 0 or more of x
# x+    → matches 1 or more of x
# x*?   → non-greedy version of x* (match as little as possible)
# x+?   → non-greedy version of x+ (match as little as possible)
# .*    → greedy match: match as many characters as possible
# .*?   → non-greedy match: match as few characters as possible
# ^spam → string must start with "spam"
# spam$ → string must end with "spam"
# .     → matches any single character except newline
# \d    → digit (0-9)
# \w    → word character (letters, digits, underscore)
# \s    → whitespace (space, tab, newline)
# \D, \W, \S → negations of \d, \w, \s
# [abc] → matches 'a' or 'b' or 'c'
# [^abc] → matches any character except 'a', 'b', or 'c'
# ===============================