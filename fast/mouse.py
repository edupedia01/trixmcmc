from pynput.mouse import Button, Controller

import time

mouse = Controller()

def fclick(x, y, t):
    mouse.position = (x, y)
    time.sleep(0.1)
    mouse.press(Button.left)
    time.sleep(0.1)
    mouse.release(Button.left)
    time.sleep(t)


def fcoords():
    time.sleep(3)
    print('The current pointer position is {0}'.format(
    mouse.position))