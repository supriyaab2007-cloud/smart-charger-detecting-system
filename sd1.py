import psutil
import time
import os
import threading
from plyer import notification
import tkinter as tk

def monitor_charging():
    limit_time = int(entry.get()) * 60
    start_time = None

    while True:
        battery = psutil.sensors_battery()

        if battery.power_plugged:
            if start_time is None:
                start_time = time.time()

            elapsed = time.time() - start_time

            status_label.config(text=f"Battery: {battery.percent}%")

            if elapsed >= limit_time:
                notification.notify(
                    title="Charging Limit Reached",
                    message="System will shutdown soon!",
                    timeout=10
                )

                os.system("shutdown /s /t 10")
                break
        else:
            status_label.config(text="Not Charging")
            start_time = None

        time.sleep(10)

def start_monitor():
    thread = threading.Thread(target=monitor_charging)
    thread.start()

app = tk.Tk()
app.title("Smart Charging Monitor")
app.geometry("300x200")

tk.Label(app, text="Charging Time Limit (minutes)").pack()

entry = tk.Entry(app)
entry.pack()

start_btn = tk.Button(app, text="Start Monitoring", command=start_monitor)
start_btn.pack(pady=10)

status_label = tk.Label(app, text="Status: Waiting")
status_label.pack()

app.mainloop()