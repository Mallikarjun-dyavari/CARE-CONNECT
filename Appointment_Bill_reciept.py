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
ab.title("BILL RECIEPT")
ab.geometry('400x300+500+150')
ab.resizable(0,0)
ab.get_themes()
ab.set_theme('breeze')

lb=Label(ab,text="Bill Reciept",font=('Microsoft Himalaya',30,"bold"))
lb.place(x=130,y=20)

lb1=Label(ab,text="Appoitment Fee : 500/-",font=('Microsoft Himalaya',20,"bold"))
lb1.place(x=100,y=100)

lb2=Label(ab,text="Consultant Fee : 1500/-",font=('Microsoft Himalaya',20,"bold"))
lb2.place(x=100,y=140)

lb3=Label(ab,text="Total Fee : 2000/-",font=('Microsoft Himalaya',20,"bold"))
lb3.place(x=130,y=180)

def pay():
    webbrowser.open("https://www.upilinks.in/payment-link/upi1680867999")

b1=ttk.Button(ab,text="Pay Now",command=pay)
b1.place(x=160,y=230)

ab.mainloop()
