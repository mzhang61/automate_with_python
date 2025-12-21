import pyautogui
import time

# Give yourself time to switch to the drawing window
time.sleep(5)

# Click once to make the window active
pyautogui.click()

distance = 300
change = 20

while distance > 0:
    # Move right
    pyautogui.drag(distance, 0, duration=0.2, button='left')
    distance = distance - change

    # Move down
    pyautogui.drag(0, distance, duration=0.2, button='left')

    # Move left
    pyautogui.drag(-distance, 0, duration=0.2, button='left')
    distance = distance - change

    # Move up
    pyautogui.drag(0, -distance, duration=0.2, button='left')