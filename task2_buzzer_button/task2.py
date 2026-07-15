from pyfirmata import Arduino, util
import time

PORT = "COM10"
board = Arduino(PORT)
it = util.Iterator(board)
it.start()

# 7-segment pins (a,b,c,d,e,f,g)
pins = [
    board.get_pin('d:7:o'),
    board.get_pin('d:6:o'),
    board.get_pin('d:5:o'),
    board.get_pin('d:11:o'),
    board.get_pin('d:10:o'),
    board.get_pin('d:8:o'),
    board.get_pin('d:9:o')
]

# Buzzer
buzzer = board.get_pin('d:3:o')

# Button (INPUT_PULLUP logic)
button = board.get_pin('d:2:i')
raw_btn = board.digital[2]
raw_btn.enable_reporting()
try:
    raw_btn.write(0)  # enable internal pull-up
except:
    pass
time.sleep(0.2)

# Common-anode patterns (0 = ON, 1 = OFF)
digits = [
    [1,1,1,1,1,1,0],  # 0
    [0,1,1,0,0,0,0],  # 1
    [1,1,0,1,1,0,1],  # 2
    [1,1,1,1,0,0,1],  # 3
    [0,1,1,0,0,1,1],  # 4
    [1,0,1,1,0,1,1],  # 5
    [1,0,1,1,1,1,1],  # 6
    [1,1,1,0,0,0,0],  # 7
    [1,1,1,1,1,1,1],  # 8
    [1,1,1,1,0,1,1]   # 9
]

def show_digit(n: int):
    n = max(0, min(9, int(n)))
    pat = digits[n]
    for i in range(7):
        pins[i].write(pat[i])

def clear():
    for p in pins:
        p.write(0)

def beep(times=3, delay=0.5):
    for _ in range(times):
        buzzer.write(1)
        time.sleep(delay)
        buzzer.write(0)
        time.sleep(delay)

# Debounce + edge detection
DEBOUNCE_SEC = 0.05
last_reading = 1
debounced = 1
last_change_t = time.monotonic()

def btn_pressed_event() -> bool:
    global last_reading, debounced, last_change_t
    val = button.read()
    if val is None:
        val = last_reading
    else:
        val = 1 if val else 0
    now = time.monotonic()
    if val != last_reading:
        last_change_t = now
        last_reading = val
    if (now - last_change_t) >= DEBOUNCE_SEC and val != debounced:
        debounced = val
        if debounced == 0:  # falling edge = pressed
            return True
    return False

# Non-blocking countdown state machine
running = False
current = 9
last_tick = time.monotonic()

def start_or_resume():
    global running, current, last_tick
    if current < 0 or current > 9:
        current = 9
        show_digit(current)
    running = True
    last_tick = time.monotonic()

def pause():
    global running
    running = False

print("Ready! Button: start/pause. Buzzer beeps 3x at 0.")
clear()
show_digit(9)

while True:
    if btn_pressed_event():
        if running:
            pause()
        else:
            start_or_resume()

    if running:
        now = time.monotonic()
        if (now - last_tick) >= 1.0:
            last_tick = now
            current -= 1
            if current >= 0:
                show_digit(current)
            if current == 0:
                beep(3, 0.5)
                clear()
                running = False
                current = -1
    time.sleep(0.005)
