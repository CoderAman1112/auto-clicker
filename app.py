import pyautogui as pg
import keyboard
import time

def start():
        clicking = False
        while True:
            if keyboard.is_pressed("f"):
                clicking = not clicking
                time.sleep(0.3)

            elif keyboard.is_pressed("g"):
                clicking = False
                time.sleep(0.3)

            if clicking:
                for i in range(10):
                    pg.click()
                    time.sleep(0)

start()
