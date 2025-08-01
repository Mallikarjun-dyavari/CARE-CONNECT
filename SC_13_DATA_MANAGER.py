from tkinter import*
import ttkthemes
from tkinter import ttk
from tkinter import messagebox
import webbrowser
import os

b=ttkthemes.ThemedTk()
b.title("Hospital Data Book")
b.geometry('1100x619+100+040')
b.resizable(0,0)
b.get_themes()
b.set_theme('breeze')

lb1=Label(b,text="Hospital Data Manager",font=('Microsoft Himalaya',30,"bold"),fg="grey1")
lb1.place(x=430,y=30)

bg=PhotoImage(file="bgimg6.png")
bglabel=Label(b,image=bg)
bglabel.pack()

def importnew():
    os.system("SC_19_NEW_USER.py")

def importsearch():
    os.system("SC_20_SEARCH_USER.py")

def importexit():
    b.destroy()

def importupdate():
    os.system("SC_21_UPDATE_USER.py")

def importshow():
    os.system("SC_22_SHOW_DATA.py")

def importdelete():
    os.system("SC_23_DELETE_DATA.py")

#Labels
lb1=Label(b,text="Hospital Data Manager",font=('Microsoft Himalaya',50,"bold"),bg="white")
lb1.place(x=500,y=100)

#Buttons
b1=ttk.Button(b,text="New Patient",command=importnew)
b1.place(x=550,y=230)

b2=ttk.Button(b,text="Search",command=importsearch)
b2.place(x=750,y=230)

b3=ttk.Button(b,text="Update Data",command=importupdate)
b3.place(x=550,y=330)

b4=ttk.Button(b,text="Total Data",command=importshow)
b4.place(x=750,y=330)

b5=ttk.Button(b,text="Delete Data",command=importdelete)
b5.place(x=550,y=430)

b6=ttk.Button(b,text="Exit",command=importexit)
b6.place(x=750,y=430)

b.mainloop()
