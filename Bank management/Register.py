import random
from functools import partial
from tkinter import *
from tkinter import messagebox
import os
top = Tk()
top.geometry("600x750")
top.title("Register")
top.configure(bg='#e6f2ff')

def data(n, e, m, u, p):
    if not (n.get() and e.get() and m.get() and u.get() and p.get()):
        messagebox.showinfo("Warning", "Please fill all details")
        return
    else:
        with open("register.txt", "w") as f:
            reg = {
                "accno": random.randint(1000, 9999),
                "nameregister": n.get(),
                "emailregister": e.get(),
                "mobileregister": m.get(),
                "usernameregister": u.get(),
                "passwordregister": p.get(),
                "accbal": 1000
            }
            f.write(str(reg) + "\n")

        messagebox.showinfo("Success", "Registration Successful!")
        top.destroy()
        os.system('login.py')
regtitle = Label(top, text="Create Your Account", font=("Arial", 30, "bold"),
                 bg='#004080', fg="white", padx=10, pady=10)
regtitle.pack(pady=30)
def create_labeled_entry(parent, text, var, y):
    label = Label(parent, text=text, font=("Arial", 18, "bold"),
                  bg="#004080", fg="white", width=12, anchor="w")
    label.place(x=50, y=y)
    entry = Entry(parent, textvariable=var, font=("Arial", 18), width=20)
    entry.place(x=250, y=y)
    return entry

name = StringVar()
email = StringVar()
mobile = StringVar()
username = StringVar()
password = StringVar()

create_labeled_entry(top, "Name", name, 130)
create_labeled_entry(top, "Email", email, 200)
create_labeled_entry(top, "Mobile No.", mobile, 270)
create_labeled_entry(top, "Username", username, 340)
create_labeled_entry(top, "Password", password, 410).config(show="*")
data_partial = partial(data, name, email, mobile, username, password)

reg_btn = Button(top, text="Register", font=("Arial", 20, "bold"),
                 bg="#0066cc", fg="white", width=15, pady=5,
                 activebackground="#005cbf", command=data_partial)
reg_btn.place(x=190, y=500)

top.mainloop()
