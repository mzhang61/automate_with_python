import pyautogui
# Get current mouse position
print(pyautogui.position())
p = pyautogui.position()
print(p[0])
print(p.x)

# Move mouse to (10, 5) and click.
pyautogui.click(10, 5)

# pyautogui.mouseDown(), which only pushes the mouse button down
#  pyautogui.mouseUp(）

# As a further convenience, the pyautogui.doubleClick() function will perform two clicks with the left mouse button
# while the pyautogui.rightClick() and pyautogui.middleClick() functions will perform a click with the right and middle mouse buttons, respectively.
