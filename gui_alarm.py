from tkinter import *
from datetime import datetime, timedelta
import time
import threading
import pygame

pygame.mixer.init()

root = Tk()
root.title("Alarm Clock")
root.geometry("400x350")
root.configure(bg="#1e1e1e")

alarm_time = ""

# Update current time
def update_clock():
    current_time = datetime.now().strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    root.after(1000, update_clock)

# Set alarm
def set_alarm():
    global alarm_time
    alarm_time = entry.get()

    status_label.config(text=f"Alarm set for {alarm_time}")

    def alarm():
        while True:
            current_time = datetime.now().strftime("%H:%M:%S")

            if current_time == alarm_time:
                if root.winfo_exists():
                    status_label.config(text="Wake Up! Alarm Ringing 🔔")

                pygame.mixer.music.load("alarm.mp3")
                pygame.mixer.music.play()
                break

            time.sleep(1)

    threading.Thread(target=alarm, daemon=True).start()

# Stop alarm
def stop_alarm():
    pygame.mixer.music.stop()
    status_label.config(text="Alarm Stopped")

# Snooze for 5 minutes
def snooze_alarm():
    global alarm_time

    pygame.mixer.music.stop()

    snooze_time = datetime.now() + timedelta(minutes=5)
    alarm_time = snooze_time.strftime("%H:%M:%S")

    status_label.config(text=f"Snoozed till {alarm_time}")

    threading.Thread(target=check_snooze, daemon=True).start()

# Check snooze alarm
def check_snooze():
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")

        if current_time == alarm_time:
            status_label.config(text="Wake Up! Alarm Ringing 🔔")
            pygame.mixer.music.load("alarm.mp3")
            pygame.mixer.music.play()
            break

        time.sleep(1)


# Heading
heading = Label(
    root,
    text="Alarm Clock",
    font=("Arial", 24),
    bg="#1e1e1e",
    fg="white"
)
heading.pack(pady=10)

# Current time display
clock_label = Label(
    root,
    font=("Arial", 20),
    bg="#1e1e1e",
    fg="cyan"
)
clock_label.pack()

# Alarm input label
Label(
    root,
    text="Enter Alarm Time (HH:MM:SS)",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
).pack(pady=10)

# Entry box
entry = Entry(
    root,
    font=("Arial", 14),
    justify="center"
)
entry.pack()

# Set Alarm button
Button(
    root,
    text="Set Alarm",
    bg="black",
    fg="white",
    width=15,
    command=set_alarm
).pack(pady=10)

# Stop Alarm button
Button(
    root,
    text="Stop Alarm",
    bg="red",
    fg="white",
    width=15,
    command=stop_alarm
).pack(pady=5)

# Snooze button
Button(
    root,
    text="Snooze 5 min",
    bg="orange",
    fg="black",
    width=15,
    command=snooze_alarm
).pack(pady=5)

# Status label
status_label = Label(
    root,
    text="",
    bg="#1e1e1e",
    fg="lightgreen",
    font=("Arial", 12)
)
status_label.pack(pady=15)

update_clock()

root.mainloop()