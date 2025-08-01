from tkinter import*
import ttkthemes
import tkinter as tk
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry
import os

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

def exit():
    b.destroy()
    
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

lb1=Label(b,text="Doctors Avaialable",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=300,y=25)

mycursor.execute("select * from doctor")
for row in mycursor.fetchall():
    tree.insert("","end",values=row)


b2=ttk.Button(b,text="Exit", command=exit)
b2.place(x=330,y=540)

b.mainloop()
