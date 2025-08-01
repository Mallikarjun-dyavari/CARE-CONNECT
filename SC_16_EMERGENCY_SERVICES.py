from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry
import webbrowser
import os
from tkinter import filedialog
from tkinter import filedialog
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

ab=ttkthemes.ThemedTk()
ab.title("EMERGENCY SERVICES")
ab.geometry('400x300+500+150')
ab.resizable(0,0)
ab.get_themes()
ab.set_theme('breeze')

lb=Label(ab,text="Emergency Services",font=('Microsoft Himalaya',30,"bold"))
lb.place(x=110,y=20)

lb1=Label(ab,text="Location",font=('Microsoft Himalaya',20,"bold"))
lb1.place(x=80,y=100)

lb2=Label(ab,text="Mobile No.",font=('Microsoft Himalaya',20,"bold"))
lb2.place(x=80,y=140)

e1=ttk.Entry(ab,width=15)
e1.place(x=210,y=100)

e2=ttk.Entry(ab,width=15)
e2.place(x=210,y=140)


def submit():
    messagebox.showinfo("EMERGENCY SERVICES",f"An Ambulance Is Sent To {e1.get()}\n\n\tSTAY ALERT!")
    
b1=ttk.Button(ab,text="Submit",command=submit)
b1.place(x=160,y=220)

ab.mainloop()
