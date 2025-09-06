from tkinter import *
from tkinter import messagebox

top = Tk()
top.geometry("550x450")
top.title("Check Balance")
top.configure(bg='#e6f2ff')
title = Label(top, text="Check Balance", font=("Verdana", 30, "bold"),
              bg="#004080", fg="white", padx=10, pady=10)
title.pack(pady=30)
accl = Label(top, text="Account No.", font=("Arial", 18, "bold"),
             bg="#004080", fg="white", anchor="w", width=20)
accl.place(x=150, y=130)
accno_var = StringVar()
acc_entry = Entry(top, font=("Arial", 18), width=20, textvariable=accno_var)
acc_entry.place(x=150, y=170)

def check_balance():
    acc = accno_var.get()
    if acc:
        messagebox.showinfo("Balance", f"Account {acc} has ₹1000 balance.")
    else:
        messagebox.showwarning("Input Error", "Please enter Account Number")

check_btn = Button(top, text="Check Balance", font=("Arial", 18, "bold"),
                   bg="#0066cc", fg="white", width=18, pady=5,
                   activebackground="#005cbf", command=check_balance)
check_btn.place(x=150, y=250)

top.mainloop()
