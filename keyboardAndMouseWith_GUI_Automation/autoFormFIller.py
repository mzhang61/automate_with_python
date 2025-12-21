#! python3
# formFiller.py - Automatically fills in the form.

import pyautogui
import time

formData = [
    {'name': 'Alice', 'fear': 'eavesdroppers', 'source': 'wand', 'robocop': 4, 'comments': 'Tell Bob I said hi.'},
    {'name': 'Bob', 'fear': 'bees', 'source': 'amulet', 'robocop': 4, 'comments': 'n/a'},
    {'name': 'Carol', 'fear': 'puppets', 'source': 'crystal ball', 'robocop': 1, 'comments': 'Please take the puppets out of the break room.'},
    {'name': 'Alex Murphy', 'fear': 'ED-209', 'source': 'money', 'robocop': 5, 'comments': 'Protect the innocent. Serve the public trust. Uphold the law.'},
]

# Give the user a chance to kill the script quickly by moving mouse to a screen corner
pyautogui.FAILSAFE = True

# Pause after each PyAutoGUI call
pyautogui.PAUSE = 0.5

print('Ensure that the browser window is active and the form is loaded!')

# NOTE: The book code expects you to have already clicked into the form page.
for person in formData:
    print('>>> 5-SECOND PAUSE TO LET USER PRESS CTRL-C <<<')
    time.sleep(5)

    print('Entering %s info...' % (person['name']))

    # Move focus to the first field (depends on where your cursor is)
    pyautogui.write(['\t', '\t'], interval=0.05)

    # Name
    pyautogui.write(person['name'] + '\t', interval=0.02)

    # Greatest Fear(s)
    pyautogui.write(person['fear'] + '\t', interval=0.02)

    # Source of Wizard Powers (dropdown)
    if person['source'] == 'wand':
        pyautogui.write(['down', '\t'], interval=0.05)
    elif person['source'] == 'amulet':
        pyautogui.write(['down', 'down', '\t'], interval=0.05)
    elif person['source'] == 'crystal ball':
        pyautogui.write(['down', 'down', 'down', '\t'], interval=0.05)  # ✅ fixed '\t'
    elif person['source'] == 'money':
        pyautogui.write(['down', 'down', 'down', 'down', '\t'], interval=0.05)

    # RoboCop field (radio/scale)
    if person['robocop'] == 1:
        pyautogui.write([' ', '\t'], interval=0.05)
    elif person['robocop'] == 2:
        pyautogui.write(['right', '\t'], interval=0.05)
    elif person['robocop'] == 3:
        pyautogui.write(['right', 'right', '\t'], interval=0.05)
    elif person['robocop'] == 4:
        pyautogui.write(['right', 'right', 'right', '\t'], interval=0.05)
    elif person['robocop'] == 5:
        pyautogui.write(['right', 'right', 'right', 'right', '\t'], interval=0.05)

    # Additional Comments
    pyautogui.write(person['comments'] + '\t', interval=0.02)

    # Submit (ENTER often activates the focused submit button, but depends on the form)
    time.sleep(0.5)
    pyautogui.press('enter')
    print('Submitted form.')
    time.sleep(5)

