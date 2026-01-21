
"""
Author: Madhava Reddy Yeruva
Copyright (c) 2025 Madhava Reddy Yeruva. All rights reserved.
Description: GUI to control Conrad 197730 relay box relays 1-8 via COM port.
"""


import serial
import time
import tkinter as tk
from tkinter import messagebox


# Custom Tkinter GUI class for Conrad 197730 Relay Control
class RelayControlApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Conrad 197730 Relay Control")
        self.geometry("400x480")
        self.configure(bg="#232946")

        self.relay_states = [False] * 8
        self.com_port_var = tk.StringVar(value="COM7")

        self._build_gui()

    def _build_gui(self):
        # Author label
        tk.Label(self, text="Author: Madhava Reddy Yeruva", font=("Segoe UI", 11, "italic"), fg="#eebbc3", bg="#232946").pack(pady=(10,2))

        # COM port entry
        com_frame = tk.Frame(self, bg="#232946")
        com_frame.pack(pady=(8,2))
        tk.Label(com_frame, text="COM Port:", font=("Segoe UI", 12, "bold"), fg="#b8c1ec", bg="#232946").pack(side="left")
        tk.Entry(com_frame, textvariable=self.com_port_var, width=12, font=("Segoe UI", 12), fg="#232946", bg="#eebbc3", relief="ridge", bd=3).pack(side="left", padx=8)

        # Relay controls
        relay_frame = tk.LabelFrame(self, text="Relays", font=("Segoe UI", 12, "bold"), fg="#eebbc3", bg="#232946", bd=2, relief="groove")
        relay_frame.pack(pady=12, padx=12, fill="x")

        self.relay_buttons = []
        relay_colors = ["#ff595e", "#ffca3a", "#8ac926", "#1982c4", "#6a4c93", "#eebbc3", "#b8c1ec", "#f7b801"]
        for i in range(8):
            row = tk.Frame(relay_frame, bg="#232946")
            row.pack(fill="x", pady=3)
            tk.Label(row, text=f"Relay {i+1}", width=10, font=("Segoe UI", 11, "bold"), fg=relay_colors[i], bg="#232946").pack(side="left")
            btn_on = tk.Button(row, text="ON", width=8, font=("Segoe UI", 10, "bold"), fg="#232946", bg=relay_colors[i], activebackground="#d1d1e0",
                              command=lambda n=i: self.set_relay(n, True))
            btn_on.pack(side="left", padx=2)
            btn_off = tk.Button(row, text="OFF", width=8, font=("Segoe UI", 10, "bold"), fg="#232946", bg="#b8c1ec", activebackground="#eebbc3",
                               command=lambda n=i: self.set_relay(n, False))
            btn_off.pack(side="left", padx=2)
            self.relay_buttons.append((btn_on, btn_off))

        # All relays ON/OFF
        all_btn_frame = tk.Frame(self, bg="#232946")
        all_btn_frame.pack(pady=16)
        tk.Button(all_btn_frame, text="Turn ON All Relays", width=18, font=("Segoe UI", 11, "bold"), fg="#232946", bg="#8ac926", activebackground="#b8c1ec",
                  command=lambda: self.set_all_relays(True)).pack(side="left", padx=8)
        tk.Button(all_btn_frame, text="Turn OFF All Relays", width=18, font=("Segoe UI", 11, "bold"), fg="#232946", bg="#ff595e", activebackground="#eebbc3",
                  command=lambda: self.set_all_relays(False)).pack(side="left", padx=8)

        # Footer
        tk.Label(self, text="Conrad 197730 Relay Box Control", font=("Segoe UI", 12, "bold"), fg="#eebbc3", bg="#232946").pack(pady=(12,6))

    def set_relay(self, relay_num, state):
        com_port = self.com_port_var.get()
        if not com_port:
            messagebox.showerror("Error", "Please enter a COM port.")
            return
        self.relay_states[relay_num] = state
        self.send_relay_command(com_port)

    def set_all_relays(self, state):
        com_port = self.com_port_var.get()
        if not com_port:
            messagebox.showerror("Error", "Please enter a COM port.")
            return
        self.relay_states = [state] * 8
        self.send_relay_command(com_port)

    def send_relay_command(self, com_port):
        try:
            ser = serial.Serial(port=com_port, baudrate=19200, bytesize=serial.EIGHTBITS,
                               parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, timeout=1.0,
                               xonxoff=False, rtscts=False)
            time.sleep(0.5)
            ser.write(bytes([1, 1, 1, 1]))
            time.sleep(0.5)
            bitfield = 0
            for i, state in enumerate(self.relay_states):
                if state:
                    bitfield |= (1 << i)
            checksum = 3 ^ 1 ^ bitfield
            ser.write(bytes([3, 1, bitfield, checksum]))
            time.sleep(0.2)
            ser.close()
        except Exception as e:
            messagebox.showerror("Serial Error", f"Failed to send command: {e}")


if __name__ == "__main__":
    app = RelayControlApp()
    app.mainloop()
