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

b=ttkthemes.ThemedTk()
b.title("CARE CONNECT HOSPITALS")
b.geometry('800x600+320+80')
b.resizable(0,0)
b.get_themes()
b.set_theme('breeze')

mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="doctorsavailable"
        )
mycursor = mydb.cursor()

def databox():
    c=ttkthemes.ThemedTk()
    c.title("UPDATE DOCTOR AVAILABILITY")
    c.geometry('400x600+500+150')
    c.resizable(0,0)
    c.get_themes()
    c.set_theme('breeze')

    def submit():
        selected_option = option_var.get()
        messagebox.showinfo("Selected Option", f"Appointement Has Been Scheduled For {e1.get()} On {e8.get()} At {selected_option}")
        b.destroy()

    def pay():
        os.system("Appointment_Bill_reciept.py")

    def pdf():
        
        file_path = filedialog.asksaveasfilename(defaultextension="reciept.pdf", filetypes=[("PDF files", "*.pdf")])
        if file_path:

            str1 = "Patient Name    : " + e1.get()
            str2 = "Doctor Name      : " + e2.get()
            str3 = "Checkup Reason    : " + e4.get()
            str4 = "Gender    : " + e5.get()
            str5 = "Mobile Number   : " + e6.get()
            str6 = "Date   : " + e8.get()
            str7 = "Time   : " + option_var.get()
            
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
            c1.drawString(250, 390, "Total Amount : 2000/-")
            c1.drawString(265, 370, "Status : Paid")
        
            c1.save()
            messagebox.showinfo("Appointment Reciept",f"PDF saved to: {file_path}")
 

        
    lbb=Label(c,text="ENTER DETAILS",font=('Microsoft Himalaya',20,"bold"))
    lbb.place(x=120,y=40)

    lb1=Label(c,text="Patient Name",font=('Microsoft Himalaya',20))
    lb1.place(x=50,y=110)

    lb2=Label(c,text="Doctor Name",font=('Microsoft Himalaya',20))
    lb2.place(x=50,y=150)

    lb3=Label(c,text="Age",font=('Microsoft Himalaya',20))
    lb3.place(x=50,y=190)

    lb4=Label(c,text="Reason",font=('Microsoft Himalaya',20))
    lb4.place(x=50,y=230)

    lb5=Label(c,text="Gender",font=('Microsoft Himalaya',20))
    lb5.place(x=50,y=270)

    lb6=Label(c,text="Mobile Number",font=('Microsoft Himalaya',20))
    lb6.place(x=50,y=310)

    lb7=Label(c,text="Address",font=('Microsoft Himalaya',20))
    lb7.place(x=50,y=350)

    lb8=Label(c,text="Date",font=('Microsoft Himalaya',20))
    lb8.place(x=50,y=390)

    lb9=Label(c,text="Time (HH:MM)",font=('Microsoft Himalaya',20))
    lb9.place(x=50,y=430)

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

    e8=DateEntry(c, width= 13)
    e8.place(x=220,y=390)

    options=["06:00 AM  ","07:00 AM","08:00 AM","09:00 AM","10:00 AM",
                 "11:00 AM","12:00 PM","02:00 PM","03:00 PM","04:00 PM",
                 "05:00 PM","06:00 PM","07:00 PM","08:00 PM","09:00 PM",
                 "10:00 PM","11:00 PM"]

    option_var = StringVar()
    option_var.set(options[0])
    
    option_menu = OptionMenu(c, option_var, *options)
    option_menu.place(x=220,y=430)

    b1=ttk.Button(c,text="Pay Now",command=pay)
    b1.place(x=150,y=500)

    b3=ttk.Button(c,text="Get Reciept",command=pdf)
    b3.place(x=270,y=500)

    b4=ttk.Button(c,text="Sumbit", command=submit)
    b4.place(x=30,y=500)

    
    
    mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="password",
            database="doctorsavailable"
            )
    mycursor = mydb.cursor()

    sql = "SELECT * FROM doctor WHERE id = %s"
    selected=tree.selection()
    rowid=tree.item(selected,"values")[0]
    if selected:
            row_values=tree.item(selected,"values")
            if row_values and len(row_values)>0:
                    rowid=row_values[0]
                    mycursor.execute(sql, (rowid,))
                    result=mycursor.fetchone()
                    if result:
                            e2.delete(0 ,END)
                            e2.insert(0, result[1])
                    else:
                            e2.delete(0 ,END)
                            e2.insert(0, "Please Select The Doctor")
            else:
                    e2.delete(0 ,END)
                    e2.insert(0, "Invalid Selection")
    else:
            e2.delete(0 ,END)
            e2.insert(0, "Not Selected")
                            
    mydb.commit()
        
    c.mainloop()

scrollbarx=Scrollbar(b,orient=HORIZONTAL)
scrollbary=Scrollbar(b,orient=VERTICAL)
    
fr = Frame(b,bg="skyblue")
fr.place(x=0,y=80,width=780,height=420)

scrollbarx.place(x=0,y=500,width=780,height=22)
scrollbary.place(x=780,y=100,width=22,height=420)

tree = ttk.Treeview(fr)
tree.pack(fill=BOTH,expand=1)
tree.configure(yscrollcommand=scrollbary.set, xscrollcommand=scrollbarx.set)

scrollbary.configure(command=tree.yview)
scrollbarx.configure(command=tree.xview)

tree.configure(columns=("Reg. Id","Doctor Name","Specialization","Experience","Education","Available Between"))
tree.heading("#0",text="S.No",anchor=W)
tree.heading("Reg. Id",text="Reg. Id",anchor=W)
tree.heading("Doctor Name",text="Doctor Name",anchor=W)
tree.heading("Specialization",text="Specialization",anchor=W)
tree.heading("Experience",text="Experience",anchor=W)
tree.heading("Education",text="Education",anchor=W)
tree.heading("Available Between",text="Available Between",anchor=W)

tree.column("#0",stretch=NO,minwidth=20,width=0)
tree.column("#1",stretch=NO,minwidth=20,width=200)
tree.column("#2",stretch=NO,minwidth=20,width=200)
tree.column("#3",stretch=NO,minwidth=20,width=200)
tree.column("#4",stretch=NO,minwidth=20,width=200)
tree.column("#5",stretch=NO,minwidth=20,width=300)
tree.column("#6",stretch=NO,minwidth=20,width=250)

lb1=Label(b,text="Select Doctor To Schedule An Appoinment",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=160,y=25)

mycursor.execute("select * from doctor")
for row in mycursor.fetchall():
    tree.insert("","end",values=row)


b2=ttk.Button(b,text="Schedule Appointment", command=databox)
b2.place(x=330,y=540)

b.mainloop()
