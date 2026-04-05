import fast.keyboard as fk
import fast.mouse as fm
import fast.fshift as fs
import time
import random

repeats = 1 # numarul de cate ori se repeta

def start():
    fm.fclick(960, 310) # afara din setari coords

def shop():
    fk.fpress("t")
    time.sleep(0.1)
    fk.ftype("/shop Mobs 2")
    time.sleep(0.1)
    fk.fpress("enter")
    time.sleep(0.1)

def purchase():
    fm.fclick(930, 515)
    time.sleep(0.1)
    fm.fclick(1105, 495)
    time.sleep(0.15)
    fm.fclick(1070, 495)
    time.sleep(random.uniform(0.12, 0.20))
    for i in range(15):
        fm.fclick(1035, 495)
        time.sleep(random.uniform(0.03, 0.035))
    for i in range(37):
        fm.fclick(960, 575)
        time.sleep(random.uniform(0.03, 0.035))
    time.sleep(random.uniform(0.05, 0.23))

def sell():
    fk.fpress("esc")
    time.sleep(0.1)
    fk.fpress("h")
    time.sleep(0.1)
    fm.fclick(810, 635)
    time.sleep(0.1)
    fs.fshift(850, 635)
    time.sleep(0.1)
    fm.fclick(1105, 575)
    fk.fpress("esc")
    time.sleep(random.uniform(0.05, 0.23))

def main():
    start()
    time.sleep(random.uniform(0.2, 0.5))
    shop()
    time.sleep(random.uniform(0.2, 0.5))
    purchase()
    time.sleep(random.uniform(0.2, 0.5))
    sell()

# fm.fcoords()
for i in range(repeats):
    main()