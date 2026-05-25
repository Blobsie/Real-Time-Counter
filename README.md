# Real-Time BCD Counter Digital Clock ⏰⚡

A hardware-logic-based digital clock and real-time BCD (Binary Coded Decimal) counter. Designed, simulated, and routed in **Proteus ARES / ISIS** using standard CMOS/TTL discrete integrated circuits, and accompanied by a **Python logic simulator**. Developed as a final project for the Digital Integrated Circuits (DIC201) course at FPT University.

## 🌟 Overview

The **Real-Time BCD Counter Clock** is a hardware-only digital clock system that functions without any microcontroller or microprocessor. Instead, it utilizes pure discrete logic ICs to count, cascade, decode, and display time (Hours:Minutes:Seconds) in real-time. 

A **NE555 Timer** is configured in Astable mode to emit a stable $1\text{Hz}$ clock pulse, driving a chain of three cascaded **CD4518 Dual BCD Up-Counters**. The binary-coded decimal outputs are then converted via **CD4511 BCD-to-7-Segment Decoders** to drive six common-cathode 7-segment LED displays. The modulo-60 (for seconds/minutes) and modulo-24 (for hours) limits are enforced using discrete logic gates (**CD4081 AND** & **CD4071 OR**).

---

## 🛠️ System Features

*   **Zero-Microcontroller Architecture:** Built purely on discrete digital logic ICs, showcasing fundamental hardware circuit design.
*   **NE555 Frequency Tuning:** Utilizes an astable multivibrator circuit where clock frequency ($1\text{Hz}$) can be adjusted via an onboard potentiometer.
*   **Cascaded Counting (CD4518):** Cascades BCD counting triggers across units and tens digits for seconds, minutes, and hours.
*   **AND/OR Gate Modulo Feedback:** Employs combinational logic gates to detect count thresholds (e.g. 60 for minutes, 24 for hours) and trigger instantaneous synchronous clears to reset the counters.
*   **LED 7-Segment Decoders (CD4511):** Integrates standard latch-decoder-driver ICs to control the six digits on common-cathode LED displays.
*   **Interactive Python Simulation:** Includes a beautiful desktop simulation written in Python using **Tkinter** that emulates the behavior of the CD4518 counter registers, CD4511 segment decoding, and NE555 clock pulses.

---

## 📐 Component Bill of Materials (BOM)

| Component | IC Model | Qty | Purpose |
|---|---|---|---|
| **Astable Timer** | `NE555` | 1 | Generates the $1\text{Hz}$ pulse train (clock signal) |
| **Dual BCD Counter** | `CD4518` | 3 | Cascaded counter registers (Mod-10 / Mod-6) |
| **BCD-to-7-Segment Decoder**| `CD4511` | 6 | Decodes 4-bit BCD input to drive 7-segment display segments |
| **7-Segment Display** | Common Cathode | 6 | Displays digits ($0-9$) |
| **2-Input AND Gates** | `CD4081` | 1 | Detects "6" on tens (seconds/minutes) and "24" limit on hours |
| **2-Input OR Gates** | `CD4071` | 1 | Combines manual reset inputs and modulo reset signals |
| **Bypass Capacitors** | `100nF` / `100uF` | 7 | Filters high-frequency noise and stabilizes voltage rails |
| **Current Limiting Resistors**| `330Ω` | 42 | Protects 7-segment LED segments from overcurrent |

---

## 🔄 Schematic Logic & Timing Flow

```mermaid
graph TD
    A[NE555 Timer - 1Hz Pulse] -->|Clock Signal| B[Seconds Counter CD4518]
    B -->|BCD Output| C[Seconds Decoder CD4511]
    C -->|7 Segments| D[Seconds Display 7-Seg]
    
    B -->|60-Count Carry AND Gate| E[Minutes Counter CD4518]
    E -->|BCD Output| F[Minutes Decoder CD4511]
    F -->|7 Segments| G[Minutes Display 7-Seg]
    
    E -->|60-Count Carry AND Gate| H[Hours Counter CD4518]
    H -->|BCD Output| I[Hours Decoder CD4511]
    I -->|7 Segments| J[Hours Display 7-Seg]
    
    H -->|24-Count Clear AND/OR Gates| K[Hours Counter Reset]
    K -.->|Resets| H
```

---

## 🖥️ Running the Python Simulation

The project includes a Python simulator that mimics the hardware digital clock's discrete IC gates and timing.

### Prerequisites
*   Python 3.x installed
*   Tkinter library (included by default on most Python distributions)

### Instructions
1. Navigate to the project directory:
   ```bash
   cd simulation
   ```
2. Launch the simulator:
   ```bash
   python DigitalClockSimulation.py
   ```
3. Control the simulation using the GUI buttons to **Reset** the registers or **Pause** the NE555 clock line.

---

## 👥 Authors

This project was designed, simulated, and verified by Group 4 of class **IC2007** (Semiconductor Manufacturing Technology major) at FPT University:
*   **Nguyen Duc Duy** - Lead Hardware Architect & PCB Layout Engineer
*   Nguyễn Thanh Lâm
*   Đỗ Quang Việt Bách
*   Phan Trần Duy Khương
*   Phạm Hữu Quốc Khang
