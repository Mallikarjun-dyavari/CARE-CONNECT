from tkinter import*
from tkinter import messagebox
import ttkthemes
from tkinter import ttk
import os
import mysql.connector

  
#Creating Window
a1=ttkthemes.ThemedTk()
a1.title("SIGN UP")
a1.geometry('1180x680+80+10') 
a1.resizable(0,0)
a1.get_themes()
a1.set_theme('breeze')

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="login"
)
cursor = db.cursor()

#Applying BackGround Image
bg=PhotoImage(file="bgimg4.png")
bglabel=Label(a1,image=bg)
bglabel.pack()

#Labels And Entry Boxes
lb=Label(a1,text="SIGN UP",font=('Microsoft Himalaya',45,"bold"),bg="white")
lb.place(x=170,y=150)

lb1=Label(a1,text="User Name",font=('Microsoft Himalaya',20),bg="white")
lb1.place(x=150,y=240)

lb2=Label(a1,text="Password",font=('Microsoft Himalaya',20),bg="white")
lb2.place(x=150,y=300)

e1=ttk.Entry(a1,width=15)
e1.place(x=250,y=240)

e2=ttk.Entry(a1,width=15,show="*")
e2.place(x=250,y=300)

def signup():
    username = e1.get()
    password = e2.get()

    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    existing_user = cursor.fetchone()

    if not username or not password:
        messagebox.showerror("Sign Up", "Username And Password Are Required!")
    else:
        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        existing_user = cursor.fetchone()

        if existing_user:
            messagebox.showerror("Sign Up", "Username already exists!")
        else:
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
            db.commit()
            messagebox.showinfo("Sign Up", "Signup Successfull!")
            a1.destroy()
            os.system("SC_5_LOGIN.py")


b1= ttk.Button(a1,text="Sign Up",command=signup)
b1.place(x=200,y=360)

lb3=Label(a1,text="Already Have An Account ?",font=('Microsoft Himalaya',18),bg="white")
lb3.place(x=150,y=450)

def login():
    os.system("SC_5_LOGIN.py")

b2= ttk.Button(a1,text="Login",command=login)
b2.place(x=200,y=500)

a1.mainloop()






  
