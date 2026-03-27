import logging

logging.getLogger("obsws_python").setLevel(logging.CRITICAL)
logging.getLogger("websocket").setLevel(logging.CRITICAL)

import tkinter as tk
import obsws_python as obs
import time

HOST = "localhost"
PORT = 4455
PASSWORD = "fablab"

CHECK_INTERVAL = 1000  # ms


class OnAirDisplay:

    def __init__(self, root):
        self.root = root
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="black")
        self.root.config(cursor="none")

        self.frame = tk.Frame(
            root,
            bg="black",
            highlightthickness=20,
            highlightbackground="black"
        )

        self.clock_label = tk.Label(
            root,
            text="",
            font=("Arial", 200, "bold"),
            fg="white",
            bg="black"
        )

        self.clock_label.pack(anchor="n", pady=20)

        self.frame.pack(expand=True)

        self.label = tk.Label(
            self.frame,
            text="",
            font=("Arial", 300, "bold"),
            fg="black",
            bg="black"
        )

        self.label.pack(padx=100, pady=50)

        self.client = None

        self.update_state()
        self.update_clock()
    
    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.clock_label.config(text=current_time)
        self.root.after(1000, self.update_clock)

    def connect_obs(self):
        if self.client is not None:
            return True

        try:
            self.client = obs.ReqClient(
                host=HOST,
                port=PORT,
                password=PASSWORD,
                timeout=0.1
            )
            return True

        except Exception:
            self.client = None
            return False

    def disconnect_obs(self):
        try:
            if self.client:
                self.client.disconnect()
        except Exception:
            pass

        self.client = None

    def get_obs_state(self):

        try:
            stream = self.client.get_stream_status()
            record = self.client.get_record_status()

            if stream.output_active or record.output_active:
                return "LIVE"
            else:
                return "IDLE"

        except Exception:
            self.disconnect_obs()
            return "OFF"

    def update_state(self):

        if not self.connect_obs():
            self.set_display("OFF")

        else:
            state = self.get_obs_state()
            self.set_display(state)

        self.root.after(CHECK_INTERVAL, self.update_state)

    def set_display(self, state):

        if state == "LIVE":

            self.label.configure(fg="red", text="ON AIR", font=("Arial", 300, "bold"))
            self.frame.configure(highlightbackground="red")

        elif state == "IDLE":

            self.label.configure(fg="green", text="STANDBY", font=("Arial", 200, "bold"))
            self.frame.configure(highlightbackground="green")

        else:

            self.label.configure(fg="black", text="")
            self.frame.configure(highlightbackground="black")


root = tk.Tk()
app = OnAirDisplay(root)

root.mainloop()