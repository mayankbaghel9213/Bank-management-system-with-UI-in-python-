from tkinter import *
import os

# Window setup
top = Tk()
top.geometry("500x350")
top.title("Home")
top.configure(bg='#e6f2ff')


def dep1():
    top.destroy()
    os.system("deposit.py")

def withdraw1():
    top.destroy()
    os.system("withdraw.py")

def check1():
    top.destroy()
    os.system("check2.py")

# ==== Title ====
homel = Label(top, text="Welcome to Home", font=("Arial", 28, "bold"),
              bg="#004080", fg="white", padx=10, pady=10)
homel.pack(pady=30)

# ==== Button Styling ====
btn_style = {
    "font": ("Arial", 16, "bold"),
    "bg": "#0066cc",
    "fg": "white",
    "width": 15,
    "pady": 5,
    "activebackground": "#005cbf",
    "bd": 0,
    "cursor": "hand2"
}
deposit_btn = Button(top, text="Deposit", command=dep1, **btn_style)
deposit_btn.pack(pady=10)

withdraw_btn = Button(top, text="Withdraw", command=withdraw1, **btn_style)
withdraw_btn.pack(pady=10)

check_btn = Button(top, text="Check Amount", command=check1, **btn_style)
check_btn.pack(pady=10)
top.mainloop()
