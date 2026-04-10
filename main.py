import fast.keyboard as fk
import fast.mouse as fm
import fast.fshift as fs
import time
import random

def start():
    fm.fclick(960, 310, 0) # afara din setari coords

def shop():
    fk.fpress("t", 0.1)
    fk.ftype("/shop Mobs 2", 0.1)
    fk.fpress("enter", 0.1)

def purchase():
    fm.fclick(930, 515, 0.1)
    fm.fclick(1105, 495, 0.15)
    fm.fclick(1070, 495, random.uniform(0.12, 0.20))
    for i in range(15):
        fm.fclick(1035, 495, random.uniform(0.03, 0.035))
    for i in range(9):
        fm.fclick(960, 575, random.uniform(0.03, 0.035))
    time.sleep(random.uniform(0.05, 0.23))

def craft():
    fk.fpress("esc", 0.1)
    fk.fpress("e", 0.1)
    poz = 815
    for i in range(9):
        fm.fclick(poz + (i * 35), 730, 0.025)
        fm.fclick(1030, 520, 0.025)
        fs.fshift(1105, 503)

def sell():
    fk.fpress("esc", 0.1)
    fk.fpress("t", 0.1)
    fk.ftype("/sell", 0.1)
    fk.fpress("enter", 0.1)
    fm.fclick(815, 735, 0.1)
    fs.fshift(850, 735)
    fm.fclick(1105, 575, 0)
    fk.fpress("esc", random.uniform(0.05, 0.23))

def main():
    start()
    time.sleep(random.uniform(0.2, 0.5))
    shop()
    time.sleep(random.uniform(0.2, 0.5))
    purchase()
    time.sleep(random.uniform(0.2,0.5))
    craft()
    time.sleep(random.uniform(0.2, 0.5))
    sell()

# fm.fcoords()
def loop():
    print("number of repeats:")
    repeats = int(input())
    if repeats >= 1:
        for i in range(repeats):
            main()
            print("Number of tries:" + str(i + 1) + "/" + str(repeats))
    elif repeats == 0:
        fm.fcoords()
    elif repeats <= -1:
        y = 0
        while True:
            main()
            y += 1
            print("Number of tries:" + str(y))
    else: loop()

# fm.fcoords()
loop()