import os
from tkinter import *
import ast
from tkinter import messagebox
from functools import partial
top = Tk()
top.geometry("500x400")
top.title("Login")
top.configure(bg='#e6f2ff')
def verify(u, p):
    try:
        with open('register.txt', 'r') as f:
            rawdata = f.read()
            data = ast.literal_eval(rawdata)

        if data["usernameregister"] == u.get() and data["passwordregister"] == p.get():
            messagebox.showinfo("Success", "Login Successful!")
            top.destroy()
            os.system("home.py")
        else:
            messagebox.showwarning("Warning", "Invalid Username or Password")

    except Exception as e:
        messagebox.showerror("Error", "Something went wrong!\n" + str(e))


logtitle = Label(top, text="Login to Your Account", font=("Arial", 24, "bold"),
                 bg="#004080", fg="white", padx=10, pady=10)
logtitle.pack(pady=30)


username = StringVar()
password = StringVar()

def create_labeled_entry(parent, text, var, y, is_password=False):
    label = Label(parent, text=text, font=("Arial", 16, "bold"),
                  bg="#004080", fg="white", width=10, anchor="w")
    label.place(x=40, y=y)
    entry = Entry(parent, textvariable=var, font=("Arial", 16), width=22)
    if is_password:
        entry.config(show="*")
    entry.place(x=180, y=y)
    return entry

create_labeled_entry(top, "Username", username, 130)
create_labeled_entry(top, "Password", password, 200, is_password=True)


verify_partial = partial(verify, username, password)

login_btn = Button(top, text="Login", font=("Arial", 16, "bold"),
                   bg="#0066cc", fg="white", width=15, pady=5,
                   activebackground="#005cbf", command=verify_partial)
login_btn.place(x=160, y=280)
top.mainloop()
