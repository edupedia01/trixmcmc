from pynput.keyboard import Key, Controller


import time

keyboard = Controller()

def fpress(type, t):
    if type == "enter":
        type = Key.enter
    if type == "esc":
        type = Key.esc
    keyboard.press(type)
    time.sleep(0.1)
    keyboard.release(type)
    time.sleep(t)
    

def ftype(type, t):
    keyboard.type(type)
    time.sleep(t)