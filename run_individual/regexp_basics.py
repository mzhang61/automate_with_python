import re

phoneNumRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
mo = phoneNumRegex.search('My number is 415-555-4242.')
# print('Phone number found: ' + mo.group())

# can split up groups by {}
# for example
phoneNumRegex1 = re.compile(r'(\d\d\d)-(\d\d\d-\d\d\d\d)')
mo1 = phoneNumRegex1.search('My number is 415-555-4545.')
# print(mo1.group())
# print(mo1.group(0))
# print(mo1.group(1))
# print(mo1.group(2))
areaCode, mainNumber = mo1.groups()
# print(areaCode)
# print(mainNumber)
# =================================
# reserved key word in regular expression .  ^  $  *  +  ?  {  }  [  ]  \  |  (  ) . must add \ to escape sequence

# | served as or
batRegex = re.compile(r'Bat(man|mobile|copter| bat)')
mo2 = batRegex.search('Batmobile lost a wheel')
# print(mo2.group())

# optional symbol ?
batRegex1 = re.compile(r'Bat(wo)?man')
mo3 = batRegex.search('The Adventures of Batman')
print(mo3.group())
mo4 = batRegex1.search('The Adventures of Batwoman')
print(mo4.group())

# * means 0 or more + means match one or more

# {n} n times , eg.. {3} 3 times . {3,5} min, max, {3,} min 3 times, {0,5} max 5 times

# greedy
"""
greedyHaRegex = re.compile(r'(Ha){3,5}')
mo1 = greedyHaRegex.search('HaHaHaHaHa')
print(mo1.group())   # 输出：HaHaHaHaHa
"""
# non-greedy
"""
nongreedyHaRegex = re.compile(r'(Ha){3,5}?')
mo5 = nongreedyHaRegex.search('HaHaHaHaHa')
print(mo5.group())   # output：HaHaHa
"""

"""
search only return first found
phoneNumRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
mo = phoneNumRegex.search('Cell: 415-555-9999 Work: 212-555-0000')
print(mo.group())
"""

"""
findall returns everything
phoneNumRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
phoneNumRegex.findall('Cell: 415-555-9999 Work: 212-555-0000')
output: ['415-555-9999', '212-555-0000']
"""

"""
Shorthand Character Classes
---------------------------

\d      # digit (0–9)
\D      # NOT a digit

\w      # word character: letter + digit + underscore (_)
\W      # NOT a word character

\s      # whitespace: space, tab, newline
\S      # NOT whitespace

.       # any character except newline

Custom Character Classes
------------------------
[abc]       # a, b, or c
[^abc]      # NOT a, b, or c
[a-z]       # lowercase a–z
[A-Z]       # uppercase A–Z
[a-zA-Z]    # any English letter
[0-9]       # digit (same as \d)
[0-5]       # digit 0 to 5
[a-zA-Z0-9_] # same as \w
"""

"""
# Custom Character Classes
[aeiouAEIOU]   # any vowel
[a-zA-Z0-9]    # any letter or digit
[0-5.]         # digits 0–5 or '.'

# Negative (reverse) Character Class
[^aeiouAEIOU]  # anything *except* vowels

# Key Notes
- [] lets you define your own character list.
- Inside [], symbols like . * ? ( ) DO NOT need escape.
- ^ inside [] (only at start) means NOT these characters.
"""

"""
# Meaning of ^ and $
^pattern     # must start with pattern
pattern$     # must end with pattern
^pattern$    # the ENTIRE string must match pattern
"""
beginsWithHello = re.compile(r'^Hello')
print(beginsWithHello.search('Hello, world!'))
print(beginsWithHello.search('He said hello.'))

endsWithNumber = re.compile(r'\d$')
print(endsWithNumber.search('Your number is 42'))
print(endsWithNumber.search('Your number is forty two.'))

"""
.        → matches any single character except newline
re.DOTALL will match any character
\.       → matches a literal dot

.*       → greedy match (as much as possible), also means match any character for 0 or more except new line
.*?      → non-greedy match (as little as possible)

Examples:
'.at' matches 'cat', 'hat', 'sat', 'mat', but only 'lat' from 'flat'.

Greedy vs Non-greedy:
'<.*>'    → '<To serve man> for dinner.>'
'<.*?>'   → '<To serve man>'
"""
text = "Hello world!\nThis is the second line."
pattern = re.compile(".*")
match = pattern.search(text)
print(match.group())

pattern = re.compile(".*", re.DOTALL)
match1 = pattern.search(text)
print(match1.group())

"""
Review 
?        → The previous token appears 0 or 1 time (optional)
*        → The previous token appears 0 or more times
+        → The previous token appears 1 or more times
{n}      → The previous token appears exactly n times
{n,}     → Appears at least n times
{,m}     → Appears 0 to m times
{n,m}    → Appears between n and m times
*? +? {n,m}? → Non-greedy (match as little as possible)

^spam    → The string must start with “spam”
spam$    → The string must end with “spam”

.        → Matches any character except newline
\d       → A digit
\w       → A word character (letter, digit, underscore)
\s       → A whitespace character (space/tab/newline)
\D \W \S → The opposites (not digit / not word / not whitespace)

[abc]    → Matches a, b, or c
[^abc]   → Matches any character *except* a, b, or c
"""