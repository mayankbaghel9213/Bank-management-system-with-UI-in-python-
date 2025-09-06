from tkinter import *
from tkinter import messagebox

top = Tk()
top.geometry("500x350")
top.title("Deposit")
top.configure(bg="#e6f2ff")
title = Label(top, text="Deposit", font=("Arial", 32, "bold"),
              bg="#004080", fg="white", padx=10, pady=10)
title.pack(pady=20)
amount_label = Label(top, text="Enter Amount:", font=("Arial", 20, "bold"),
                     bg="#004080", fg="white", anchor="w", width=15)
amount_label.pack(anchor="w", padx=40)
amount_var = StringVar()
amount_entry = Entry(top, textvariable=amount_var, font=("Arial", 20), width=15)
amount_entry.pack(pady=10)
def confirm_deposit():
    amount = amount_var.get()
    if amount.isdigit():
        messagebox.showinfo("Success", f"₹{amount} deposited successfully!")
    else:
        messagebox.showwarning("Invalid", "Please enter a valid number.")
confirm_btn = Button(top, text="Confirm", font=("Arial", 20, "bold"),
                     bg="#0066cc", fg="white", width=15, pady=5,
                     activebackground="#005cbf", command=confirm_deposit)
confirm_btn.pack(pady=20)

top.mainloop()
