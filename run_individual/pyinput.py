import pyinputplus as pyip


response = pyip.inputNum();
print(response)

response1 = input('Enter a number:')
print(response1)

###############################################
# PyInputPlus — Essential API Summary
###############################################

# inputStr()
# - Gets a validated string (enhanced version of input()).
# Common args:
#   blank=True              → allow empty input
#   limit=N                 → max attempts
#   timeout=seconds         → max waiting time
#   default=value           → returned if limit/timeout reached
#   allowRegexes=[...]      → allowed patterns
#   blockRegexes=[...]      → rejected patterns
# Example:
#   pyip.inputStr(blank=True)

# inputNum()
# - Gets int or float.
# Range validation:
#   min=number              → input >= min
#   max=number              → input <= max
#   greaterThan=number      → input > number
#   lessThan=number         → input < number
# Example:
#   pyip.inputNum(lessThan=100)     # must be < 100

# inputInt()
# - Gets integer only.
# Example:
#   pyip.inputInt(min=1)

# inputFloat()
# - Gets float only.

# inputYesNo()
# - Returns "yes" or "no" (lowercase).
# Optional:
#   yesVal="..."            → custom yes word
#   noVal="..."             → custom no word
# Example:
#   pyip.inputYesNo("Continue?")

# inputBool()
# - Returns True or False.

# inputChoice()
# - User must choose from given list.
# Example:
#   pyip.inputChoice(['red','blue'])

# inputMenu()
# - Same as inputChoice(), but displays a menu.

# inputEmail()
# - Valid email address only.

# inputFilepath()
# - Valid file path input.

# inputPassword()
# - Masks input with "*".

###############################################
# Custom validation — inputCustom()
###############################################
# Pass a function that:
#   - takes the user input string
#   - raises Exception if invalid
#   - returns a value (or None)
# Example:
#   def f(x):
#       if x != "ok": raise Exception("bad")
#   pyip.inputCustom(f)

###############################################
# limit / timeout / default behavior
###############################################
# limit=N          → raises RetryLimitException after N failures
# timeout=seconds  → raises TimeoutException after timeout
# default=value    → returned instead of raising error

###############################################
# allowRegexes / blockRegexes
###############################################
# allowRegexes=[r'^abc$']   → only accept matching patterns
# blockRegexes=[r'xyz']     → reject matching patterns
# allow overrides block.

###############################################
# END OF SUMMARY
###############################################


