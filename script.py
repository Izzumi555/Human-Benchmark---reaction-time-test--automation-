import pyautogui
import time

posX = 299
posY = 444
color = (75, 219, 106)

while True:
    if pyautogui.pixel(posX, posY) == color:
        pyautogui.click()
        time.sleep(1)
    else:
        print("Not Green")