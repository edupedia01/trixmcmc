from pynput.mouse import Button, Controller
from pynput.keyboard import Key, Controller
import fast
import time

keyboard = Controller()
mouse = Controller()

def fshift(x, y):
    with keyboard.pressed(Key.shift):
        for i in range (3):
            fast.mouse.fclick(x, y, 0)