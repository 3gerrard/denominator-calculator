import tkinter as tk
from tkinter import ttk
import re

def check_strength():
    password = entry.get()
    strength = 0

    # Criteria for strength
    if len(password) >= 6:
        strength += 1
    if len(password) >= 10:
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"\d", password):
        strength += 1
    if re.search(r"[^A-Za-z0-9]", password):  # special characters
        strength += 1

    # Determine level and color
    if len(password) == 0:
        level = "Please enter a password"
        color = "gray"
        bar_value = 0
    elif strength <= 2:
        level = "Weak Password"
        color = "red"
        bar_value = 30
    elif 3 <= strength <= 4:
        level = "Moderate Password"
        color = "orange"
        bar_value = 60
    else:
        level = "Strong Password"
        color = "green"
        bar_value = 100

    # Update label and progress bar
    strength_label.config(text=level, fg=color)
    progress['value'] = bar_value

# Create main window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.resizable(False, False)

# Widgets
title_label = tk.Label(root, text="Enter Your Password", font=("Arial", 14))
title_label.pack(pady=10)

entry = tk.Entry(root, show="*", font=("Arial", 12), width=30)
entry.pack(pady=5)

check_button = tk.Button(root, text="Check Strength", command=check_strength, font=("Arial", 12), bg="lightblue")
check_button.pack(pady=10)

progress = ttk.Progressbar(root, length=250, mode='determinate')
progress.pack(pady=10)

strength_label = tk.Label(root, text="", font=("Arial", 12))
strength_label.pack(pady=10)

# Run main loop
root.mainloop()
