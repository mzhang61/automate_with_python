import pyautogui
# screenshot in memory
im = pyautogui.screenshot()
# tells the color of the pixel at position 0, 0
pyautogui.pixel((0, 0))

# take a screen and comparing pixel to find submit.png, return the position
# locateOnScreen（） ： fnd one
# locateAllOnScreen(): find all
# b = pyautogui.locateOnScreen('submit.png')