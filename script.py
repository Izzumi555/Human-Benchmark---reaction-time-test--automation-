import pyautogui
import time

while True:
    if pyautogui.pixel(299, 444) == (75, 219, 106):
        pyautogui.click()
        time.sleep(1)
    else:
        print("Not Green")