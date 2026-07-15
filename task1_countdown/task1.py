from pyfirmata import Arduino, util
import time

board = Arduino("COM6")
it = util.Iterator(board)
it.start()

# Segment pin connections
a = board.get_pin("d:7:o")
b = board.get_pin("d:6:o")
c = board.get_pin("d:5:o")
d = board.get_pin("d:11:o")
e = board.get_pin("d:10:o")
f = board.get_pin("d:8:o")
g = board.get_pin("d:9:o")
dp = board.get_pin("d:4:o")

def clear():
    a.write(0); b.write(0); c.write(0); d.write(0)
    e.write(0); f.write(0); g.write(0); dp.write(0)

# Common ANODE → LED ON = 1, LED OFF = 0 (inverted logic)
def digit0():
    a.write(1); b.write(1); c.write(1); d.write(1); e.write(1); f.write(1); g.write(0)
def digit1():
    a.write(0); b.write(1); c.write(1); d.write(0); e.write(0); f.write(0); g.write(0)
def digit2():
    a.write(1); b.write(1); c.write(0); d.write(1); e.write(1); f.write(0); g.write(1)
def digit3():
    a.write(1); b.write(1); c.write(1); d.write(1); e.write(0); f.write(0); g.write(1)
def digit4():
    a.write(0); b.write(1); c.write(1); d.write(0); e.write(0); f.write(1); g.write(1)
def digit5():
    a.write(1); b.write(0); c.write(1); d.write(1); e.write(0); f.write(1); g.write(1)
def digit6():
    a.write(1); b.write(0); c.write(1); d.write(1); e.write(1); f.write(1); g.write(1)
def digit7():
    a.write(1); b.write(1); c.write(1); d.write(0); e.write(0); f.write(0); g.write(0)
def digit8():
    a.write(1); b.write(1); c.write(1); d.write(1); e.write(1); f.write(1); g.write(1)
def digit9():
    a.write(1); b.write(1); c.write(1); d.write(1); e.write(0); f.write(1); g.write(1)

while True:
    digit9(); time.sleep(1)
    digit8(); time.sleep(1)
    digit7(); time.sleep(1)
    digit6(); time.sleep(1)
    digit5(); time.sleep(1)
    digit4(); time.sleep(1)
    digit3(); time.sleep(1)
    digit2(); time.sleep(1)
    digit1(); time.sleep(1)
    digit0(); time.sleep(1)

board.exit()
