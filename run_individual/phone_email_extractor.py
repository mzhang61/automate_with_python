#! /usr/bin/env python3
# phone_email_extractor.py
# Finds phone numbers and email addresses in the clipboard text
# and copies them back to the clipboard.

import re
import pyperclip

# ==========================
# 1) Phone number regex
# ==========================
# Matches common US formats, e.g.:
#   415-555-1234
#   (415) 555-1234
#   415 555 1234
#   415.555.1234
# 不处理分机号，先简单点，方便学习

phoneRegex = re.compile(r'''
    # 整个电话号码作为一个整体匹配
    (
        (?:\+?1[\s\-\.]?)?          # optional country code, e.g. +1 or 1
        (?:\(\d{3}\)|\d{3})         # area code: (415) or 415
        [\s\-\.]?                   # optional separator (space / - / .)
        \d{3}                       # first 3 digits
        [\s\-\.]?                   # optional separator
        \d{4}                       # last 4 digits
    )
''', re.VERBOSE)

# 注意：只有最外面一层 () 是捕获组，
# 里面用 (?: ... ) = non-capturing group，所以 findall() 返回的是「完整电话号码字符串」列表


# ==========================
# 2) Email regex
# ==========================
# 简单实用版：大部分正常 email 都能匹配
emailRegex = re.compile(r'''
    [a-zA-Z0-9_.+-]+      # name part
    @                     # @
    [a-zA-Z0-9-]+         # domain first part
    (?:\.[a-zA-Z0-9-]+)+  # one or more ".something"
''', re.VERBOSE)


# ==========================
# 3) Get text from clipboard
# ==========================
text = pyperclip.paste()
if not isinstance(text, str):
    text = str(text)


# ==========================
# 4) Find all matches
# ==========================
matches = []

# phones: findall 返回的是电话号码字符串列表（因为只有一个捕获组）
phones = phoneRegex.findall(text)
emails = emailRegex.findall(text)

matches.extend(phones)
matches.extend(emails)


# ==========================
# 5) Copy results back
# ==========================
if matches:
    result_text = "PHONE NUMBERS:\n"
    result_text += "\n".join(phones) if phones else "None"
    result_text += "\n\nEMAILS:\n"
    result_text += "\n".join(emails) if emails else "None"

    pyperclip.copy(result_text)
    print("Found results and copied to clipboard:\n")
    print(result_text)
else:
    print("No phone numbers or email addresses found.")