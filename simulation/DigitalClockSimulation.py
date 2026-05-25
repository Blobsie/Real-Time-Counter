import tkinter as tk
import time

# ====== BCD TO 7-SEGMENT MAPPING LOGIC (Simulating CD4511) ======
# LED Segments are indexed as:
#      0 (a)
#    5(f)  1(b)
#      6 (g)
#    4(e)  2(c)
#      3 (d)
SEGMENTS = {
    0: (1, 1, 1, 1, 1, 1, 0), # 0
    1: (0, 1, 1, 0, 0, 0, 0), # 1
    2: (1, 1, 0, 1, 1, 0, 1), # 2
    3: (1, 1, 1, 1, 0, 0, 1), # 3
    4: (0, 1, 1, 0, 0, 1, 1), # 4
    5: (1, 0, 1, 1, 0, 1, 1), # 5
    6: (1, 0, 1, 1, 1, 1, 1), # 6
    7: (1, 1, 1, 0, 0, 0, 0), # 7
    8: (1, 1, 1, 1, 1, 1, 1), # 8
    9: (1, 1, 1, 1, 0, 1, 1)  # 9
}

class SevenSegmentDigit(tk.Canvas):
    """Simulates a single 7-segment LED display digit controlled by CD4511 BCD Decoder."""
    def __init__(self, parent, size=60, **kwargs):
        self.w = size
        self.h = size * 1.8
        super().__init__(parent, width=self.w, height=self.h, bg="#0f172a", highlightthickness=0, **kwargs)
        
        # Draw segments
        self.draw_segments()
        self.set_value(0)
        
    def draw_segments(self):
        w, h = self.w, self.h
        thickness = w * 0.12
        gap = 1
        
        # Segment coords
        self.segs = {}
        # a (top)
        self.segs[0] = self.create_polygon(thickness, 0, w-thickness, 0, w-2*thickness, thickness, 2*thickness, thickness, fill="#1e293b")
        # b (top-right)
        self.segs[1] = self.create_polygon(w, thickness, w, h/2-gap, w-thickness, h/2-gap-thickness/2, w-thickness, thickness+thickness/2, fill="#1e293b")
        # c (bottom-right)
        self.segs[2] = self.create_polygon(w, h/2+gap, w, h-thickness, w-thickness, h-thickness-thickness/2, w-thickness, h/2+gap+thickness/2, fill="#1e293b")
        # d (bottom)
        self.segs[3] = self.create_polygon(thickness, h, w-thickness, h, w-2*thickness, h-thickness, 2*thickness, h-thickness, fill="#1e293b")
        # e (bottom-left)
        self.segs[4] = self.create_polygon(0, h/2+gap, thickness, h/2+gap+thickness/2, thickness, h-thickness-thickness/2, 0, h-thickness, fill="#1e293b")
        # f (top-left)
        self.segs[5] = self.create_polygon(0, thickness, thickness, thickness+thickness/2, thickness, h/2-gap-thickness/2, 0, h/2-gap, fill="#1e293b")
        # g (middle)
        self.segs[6] = self.create_polygon(thickness, h/2, 2*thickness, h/2-thickness/2, w-2*thickness, h/2-thickness/2, w-thickness, h/2, w-2*thickness, h/2+thickness/2, 2*thickness, h/2+thickness/2, fill="#1e293b")

    def set_value(self, val):
        pattern = SEGMENTS.get(val, (0, 0, 0, 0, 0, 0, 0))
        for idx, state in enumerate(pattern):
            color = "#ef4444" if state else "#1e293b" # glowing red vs dark slate
            glow = "0 0 10px #f87171" if state else ""
            self.itemconfig(self.segs[idx], fill=color)

class RealTimeCounterApp(tk.Tk):
    """Simulates a 6-digit Digital Clock using hardware counters (CD4518) and clock pulse (NE555)."""
    def __init__(self):
        super().__init__()
        self.title("Real-Time Counter | NE555 & CD4518 Logic Simulator")
        self.configure(bg="#0b0f19")
        self.resizable(False, False)

        # State Variables (Hours, Minutes, Seconds)
        self.h_tens = 0
        self.h_units = 0
        self.m_tens = 0
        self.m_units = 0
        self.s_tens = 0
        self.s_units = 0
        
        self.is_running = True

        self.setup_ui()
        self.tick() # Start simulation loop

    def setup_ui(self):
        # Header
        header = tk.Label(self, text="CD4518 BCD COUNTER CLOCK SIMULATOR", bg="#0b0f19", fg="#3b82f6", font=("Inter", 12, "bold"))
        header.pack(pady=10)

        # LCD Frame
        self.display_frame = tk.Frame(self, bg="#0f172a", bd=3, relief=tk.RIDGE, padx=15, pady=15)
        self.display_frame.pack(padx=20, pady=10)

        # 6 Digits
        self.digits = []
        
        # Hours
        self.digits.append(SevenSegmentDigit(self.display_frame))
        self.digits.append(SevenSegmentDigit(self.display_frame))
        self.digits[-2].grid(row=0, column=0, padx=2)
        self.digits[-1].grid(row=0, column=1, padx=2)

        # Colon 1
        colon1 = tk.Label(self.display_frame, text=":", fg="#ef4444", bg="#0f172a", font=("Inter", 36, "bold"))
        colon1.grid(row=0, column=2, padx=5)

        # Minutes
        self.digits.append(SevenSegmentDigit(self.display_frame))
        self.digits.append(SevenSegmentDigit(self.display_frame))
        self.digits[-2].grid(row=0, column=3, padx=2)
        self.digits[-1].grid(row=0, column=4, padx=2)

        # Colon 2
        colon2 = tk.Label(self.display_frame, text=":", fg="#ef4444", bg="#0f172a", font=("Inter", 36, "bold"))
        colon2.grid(row=0, column=5, padx=5)

        # Seconds
        self.digits.append(SevenSegmentDigit(self.display_frame))
        self.digits.append(SevenSegmentDigit(self.display_frame))
        self.digits[-2].grid(row=0, column=6, padx=2)
        self.digits[-1].grid(row=0, column=7, padx=2)

        # Control Panel
        control_frame = tk.Frame(self, bg="#0b0f19")
        control_frame.pack(pady=15)

        self.btn_reset = tk.Button(control_frame, text="RESET COUNTER", command=self.reset_counter, bg="#ef4444", fg="white", font=("Inter", 10, "bold"), padx=10, pady=5, relief=tk.FLAT)
        self.btn_reset.pack(side=tk.LEFT, padx=10)

        self.btn_toggle = tk.Button(control_frame, text="PAUSE CLOCK (555)", command=self.toggle_clock, bg="#10b981", fg="white", font=("Inter", 10, "bold"), padx=10, pady=5, relief=tk.FLAT)
        self.btn_toggle.pack(side=tk.LEFT, padx=10)

        footer = tk.Label(self, text="Designed by Nguyen Duc Duy | DIC201 FPT University", bg="#0b0f19", fg="#64748b", font=("Inter", 8))
        footer.pack(pady=10)

    def tick(self):
        """Simulates 1 second tick pulse from the 555 Astable Multivibrator."""
        if self.is_running:
            self.increment_counter()
            self.update_display()
        self.after(1000, self.tick) # 1Hz Clock frequency

    def increment_counter(self):
        # ====== CD4518 CASCADE COUNTING LOGIC ======
        # Step 1: Increment Seconds units
        self.s_units += 1
        if self.s_units > 9:
            self.s_units = 0
            self.s_tens += 1
            
        # Step 2: Seconds modulo-60 carry
        if self.s_tens > 5:
            self.s_tens = 0
            self.m_units += 1
            
        # Step 3: Minutes units
        if self.m_units > 9:
            self.m_units = 0
            self.m_tens += 1
            
        # Step 4: Minutes modulo-60 carry
        if self.m_tens > 5:
            self.m_tens = 0
            self.h_units += 1
            
        # Step 5: Hours units
        if self.h_units > 9:
            self.h_units = 0
            self.h_tens += 1
            
        # Step 6: 24-hour reset (AND gate reset logic matching hardware)
        if self.h_tens == 2 and self.h_units == 4:
            self.h_tens = 0
            self.h_units = 0

    def update_display(self):
        self.digits[0].set_value(self.h_tens)
        self.digits[1].set_value(self.h_units)
        self.digits[2].set_value(self.m_tens)
        self.digits[3].set_value(self.m_units)
        self.digits[4].set_value(self.s_tens)
        self.digits[5].set_value(self.s_units)

    def reset_counter(self):
        # Emulate triggering the Reset pin (Pin 7 / Pin 15 of CD4518) to High
        self.h_tens = 0
        self.h_units = 0
        self.m_tens = 0
        self.m_units = 0
        self.s_tens = 0
        self.s_units = 0
        self.update_display()

    def toggle_clock(self):
        # Pause clock signals (simulate output enable or disabling 555 timer power)
        self.is_running = not self.is_running
        if self.is_running:
            self.btn_toggle.config(text="PAUSE CLOCK (555)", bg="#10b981")
        else:
            self.btn_toggle.config(text="RESUME CLOCK (555)", bg="#3b82f6")

if __name__ == "__main__":
    app = RealTimeCounterApp()
    app.mainloop()
