import pyautogui
import time

time.sleep(2)

try:
    location = pyautogui.locateOnScreen('submit.png', confidence=0.8)
    pyautogui.click(location)
except pyautogui.ImageNotFoundException:
    print('Submit button not found.')