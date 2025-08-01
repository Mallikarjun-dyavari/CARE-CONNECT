from tkinter import*
from tkinter import messagebox
import ttkthemes
from tkinter import ttk
import os
import mysql.connector

  
#Creating Window
a2=ttkthemes.ThemedTk()
a2.title("LOGIN")
a2.geometry('1087x680+80+10') 
a2.resizable(0,0)
a2.get_themes()
a2.set_theme('breeze')

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="login"
)
cursor = db.cursor()

#Applying BackGround Image
bg=PhotoImage(file="bgimg5.png")
bglabel=Label(a2,image=bg)
bglabel.pack()

lb1=Label(a2,text="User Name",font=('Microsoft Himalaya',20),bg="white")
lb1.place(x=130,y=240)

lb2=Label(a2,text="Password",font=('Microsoft Himalaya',20),bg="white")
lb2.place(x=130,y=300)

e1=ttk.Entry(a2,width=15)
e1.place(x=230,y=240)

e2=ttk.Entry(a2,width=15,show="*")
e2.place(x=230,y=300)

def login():
    username = e1.get()
    password = e2.get()

    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cursor.fetchone()

    if user:
        messagebox.showinfo("Login","Login Successfull!")
        os.system("SC_6_STAFF_MAIN.py")
        a2.destroy()
        
    else:
        messagebox.showerror("Login","Invalid Credentials")


b1= ttk.Button(a2,text="Login",command=login)
b1.place(x=190,y=380)

a2.mainloop()






  
