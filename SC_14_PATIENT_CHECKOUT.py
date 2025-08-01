from tkinter import*
import ttkthemes
import tkinter as tk
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry
import os
from tkinter import filedialog
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import webbrowser

mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="doctorsavailable"
        )
mycursor = mydb.cursor()

c=ttkthemes.ThemedTk()
c.title("PATIENT CHECKOUT")
c.geometry('400x500+500+150')
c.resizable(0,0)
c.get_themes()
c.set_theme('breeze')

def submit():
    messagebox.showinfo("Check Out", "Please Pay The Bill To Checkout")
    b.destroy()

def pay():
    webbrowser.open("https://www.upilinks.in/payment-link/upi912839608")

def pdf():

    file_path = filedialog.asksaveasfilename(defaultextension="reciept.pdf", filetypes=[("PDF files", "*.pdf")])
    if file_path:

        no_of_days = int(e6.get())
        total_amount = str(no_of_days*1000)
        str1 = "Patient Id    : " + e1.get()
        str2 = "Patient Name      : " + e2.get()
        str3 = "Gender    : " + e3.get()
        str4 = "Mobile Number    : " + e4.get()
        str5 = "Room No.   : " + e5.get()
        str6 = "No. Of Days  : " + e6.get()
        str7 = "Address   : " + e7.get()
        str8 = "Total Amount : " + (total_amount) +"/-"
            
        c1 = canvas.Canvas(file_path, pagesize=letter)
        c1.setFont("Times-Roman", 25)
        c1.drawString(100, 750, "                                                                                    ")
        c1.drawString(100, 750, "        CARE CONNECT HOSPITALS    ")
        c1.setFont("Times-Roman", 14)
        c1.drawString(100, 690, str1)
        c1.drawString(100, 650, str2)
        c1.drawString(100, 610, str3)
        c1.drawString(100, 570, str4)
        c1.drawString(100, 530, str5)
        c1.drawString(100, 490, str6)
        c1.drawString(100, 450, str7)
            
        c1.setFont("Times-Roman", 18)
        c1.drawString(250, 390, str8)
        c1.drawString(265, 370, "Status : Paid")
        
        c1.save()
        messagebox.showinfo("Appointment Reciept",f"PDF saved to: {file_path}")
 

        
lbb=Label(c,text="CHECK OUT",font=('Microsoft Himalaya',20,"bold"))
lbb.place(x=140,y=20)

lbb1=Label(c,text="ENTER DETAILS",font=('Microsoft Himalaya',20,"bold"))
lbb1.place(x=120,y=40)

lb1=Label(c,text="Patient Id",font=('Microsoft Himalaya',20))
lb1.place(x=50,y=110)

lb2=Label(c,text="Patient Name",font=('Microsoft Himalaya',20))
lb2.place(x=50,y=150)

lb3=Label(c,text="Gender",font=('Microsoft Himalaya',20))
lb3.place(x=50,y=190)

lb4=Label(c,text="Mobile Number",font=('Microsoft Himalaya',20))
lb4.place(x=50,y=230)

lb5=Label(c,text="Room No.",font=('Microsoft Himalaya',20))
lb5.place(x=50,y=270)

lb6=Label(c,text="No. Of Days",font=('Microsoft Himalaya',20))
lb6.place(x=50,y=310)

lb7=Label(c,text="Address",font=('Microsoft Himalaya',20))
lb7.place(x=50,y=350)

lb8=Label(c,text="NOTE *Per Day Charges Are 1000/-*",font=('Microsoft Himalaya',17))
lb8.place(x=70,y=390)

e1=ttk.Entry(c,width=15)
e1.place(x=220,y=110)

e2=ttk.Entry(c,width=15)
e2.place(x=220,y=150)
        
e3=ttk.Entry(c,width=15)
e3.place(x=220,y=190)

e4=ttk.Entry(c,width=15)
e4.place(x=220,y=230)

e5=ttk.Entry(c,width=15)
e5.place(x=220,y=270)

e6=ttk.Entry(c, width= 15)
e6.place(x=220,y=310)

e7=ttk.Entry(c, width= 15)
e7.place(x=220,y=350)

b1=ttk.Button(c,text="Pay Now",command=pay)
b1.place(x=150,y=430)

b2=ttk.Button(c,text="Get Reciept",command=pdf)
b2.place(x=270,y=430)

b3=ttk.Button(c,text="Sumbit", command=submit)
b3.place(x=30,y=430)

c.mainloop()

