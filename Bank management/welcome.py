import os
from tkinter import *

# Main window setup
top = Tk()
top.geometry("500x300")
top.title("Welcome to BMS")
top.configure(bg="#f0f0f0")  # Light gray background

# Title Label
title_label = Label(top, text="Welcome to BMS", font=("Arial", 24, "bold"),
                    bg="#f0f0f0", fg="#333")
title_label.pack(pady=30)

# Function to open Register
def regopen():
    top.destroy()
    os.system("Register.py")

# Function to open Login
def logopen():
    top.destroy()
    os.system("Login.py")

# Button Style
btn_style = {
    "font": ("Arial", 16),
    "width": 12,
    "bg": "#4CAF50",       # Green
    "fg": "white",
    "activebackground": "#45a049",
    "bd": 0,
    "cursor": "hand2",
    "pady": 8
}

# Register Button
register_btn = Button(top, text="Register", command=regopen, **btn_style)
register_btn.pack(pady=10)

# Change color for login button
btn_style["bg"] = "#2196F3"       # Blue
btn_style["activebackground"] = "#1e88e5"

# Login Button
login_btn = Button(top, text="Login", command=logopen, **btn_style)
login_btn.pack()

# Run main loop
top.mainloop()
