# 🔢 Week 8 - 7-Segment Display & Buzzer Control
### Team 7 | EEC3612 Embedded Systems Lab

![Arduino](https://img.shields.io/badge/Arduino-UNO-blue)
![Python](https://img.shields.io/badge/Python-3.9+-green)
![PyFirmata](https://img.shields.io/badge/PyFirmata-Library-orange)
![7-Segment](https://img.shields.io/badge/Display-7Segment-red)

---

## 👥 Team Members

| Name | Role |
|------|------|
| **Ravan Jafarov** | Team Leader, Hardware (Task 2 - Buzzer) |
| Azar Aslanov | Hardware (Task 1 - 7-Segment Display) |
| Riad Alizada | Code (Task 1 - Number sequences) |
| Hasan Aliyev | Code (Task 2 - Button + Buzzer logic) |

📅 **Date:** 23.10.2025  
🎓 **Professor:** Kim Deokhwan  
🛠️ **LA:** Rasim Mahmudov

---

## 🎯 Objective

Understand how to control and display numerical outputs using a **7-segment display** with Arduino Uno. Two experiments were performed:

1. **Task 1:** Countdown from 9 → 0 on a 7-segment display
2. **Task 2:** Same countdown + **buzzer activation** at 0 + **button** to start/pause

---

## 🔧 Components Used

- Arduino Uno
- Breadboard
- 7-segment display (Common Anode)
- 7 × 220 Ω resistors (for segments)
- 1 × 10 kΩ resistor (for buzzer/button)
- Buzzer (active/passive)
- Push button
- Jumper wires
- USB Type-B cable

---

## 📂 Project Structure

```
week8-7segment-buzzer-team7/
├── README.md
├── task1_countdown/
│   └── task1.py
├── task2_buzzer_button/
│   └── task2.py
└── images/
    ├── task1_circuit.jpg
    └── task2_circuit.jpg
```

---

## 📖 Theoretical Background

A **7-segment display** consists of 7 LEDs (segments a–g) arranged to form digits 0–9. Two types exist:

- **Common Cathode:** All cathodes → GND, segments light up with HIGH
- **Common Anode:** All anodes → +5V, segments light up with **LOW** ✅ *(used in this lab)*

Each segment is connected through a **220 Ω resistor** to limit current.

---

## 💻 Task 1: 9 → 0 Countdown

### Purpose
Control a 7-segment display to show numbers counting down from 9 to 0, demonstrating how digital outputs control individual LED segments.

### Circuit
| Segment | Arduino Pin |
|---------|-------------|
| a | D7 |
| b | D6 |
| c | D5 |
| d | D11 |
| e | D10 |
| f | D8 |
| g | D9 |
| dp | D4 |
| Common Anode | +5V |

### Code
👉 See [`task1_countdown/task1.py`](task1_countdown/task1.py)

---

## 💻 Task 2: Countdown + Buzzer + Button

### Purpose
Extend Task 1 by:
- Adding a **buzzer** that beeps 3 times when countdown reaches 0
- Adding a **push button** to start/pause the countdown
- Using **INPUT_PULLUP** logic and **debounce** for reliable button reading

### Circuit
- Buzzer → D3 via 10kΩ resistor
- Button → D2 (INPUT_PULLUP, pressed = LOW)
- 7-segment display same as Task 1

### Code Features
✅ Non-blocking state machine  
✅ Debounced button edge detection  
✅ Automatic buzzer alarm at 0  

👉 See [`task2_buzzer_button/task2.py`](task2_buzzer_button/task2.py)

---

## 🚀 How to Run

1. Upload **Standard Firmata** to Arduino via Arduino IDE
2. Install PyFirmata:
   ```bash
   pip install pyfirmata
   ```
3. Run the Python script:
   ```bash
   python task1.py   # or task2.py
   ```

⚠️ **Note:** `COM6` və ya `COM10` portunu öz Arduino portunla əvəz et.

---

## 📊 Results

✅ **Task 1:** Clear 9 → 0 countdown displayed successfully  
✅ **Task 2:** Button starts/pauses the countdown reliably  
✅ **Task 2:** Buzzer sounds 3 times at 0, then resets  
✅ **Common Anode logic** correctly applied (LOW = ON)

---

## 📝 Conclusion

This lab demonstrated:
- How to drive a 7-segment display using individual digital pins
- Common Anode vs Common Cathode wiring differences
- Combining **visual output** (display) with **audio output** (buzzer)
- Handling **GPIO input** with debouncing and edge detection
- Building a **non-blocking state machine** in Python

These skills form the basis for more complex embedded systems like **timers, clocks, and alarm devices**.

---

## 📄 License
Educational project for EEC3612 Embedded Systems course.
