import pyautogui
import time

class Program:
    def __init__(self):
        self.posX = 299
        self.posY = 444
        self.color = (75, 219, 106)

    def main(self):
        while True:
            if pyautogui.pixel(self.posX, self.posY) == self.color:
                pyautogui.click()
                time.sleep(1)
            else:
                print("Not Green")
                time.sleep(1)

if __name__ == '__main__':
    Program().main()