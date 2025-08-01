from tkinter import*
import ttkthemes
from tkinter import ttk
from tkinter import messagebox
import webbrowser
import os

x=ttkthemes.ThemedTk()
x.title("Hospital Data Book")
x.geometry('1100x619+100+40')
x.resizable(0,0)
x.get_themes()
x.set_theme('breeze')

lb1=Label(x,text="Hospital Data Manager",font=('Microsoft Himalaya',30,"bold"),fg="grey1")
lb1.place(x=430,y=30)

bg=PhotoImage(file="bgimg6.png")
bglabel=Label(x,image=bg)
bglabel.pack()

def adddoc():
    os.system("SC_7_ADD_DOCTOR.py")

def updatedoc():
    os.system("SC_8_UPDATE_DOCTOR.py")

def deldoc():
    os.system("SC_9_DELETE_DOCTOR.py")
    
def addamb():
    os.system("SC_10_ADD_AMBULANCE.py")

def updateamb():
    os.system("SC_12_UPDATE_AMBULANCE.py")

def delamb():
    os.system("SC_11_DELETE_AMBULANCE.py")

def pcheckin():
    os.system("SC_13_DATA_MANAGER.py")
    
def pcheckout():
    os.system("SC_14_PATIENT_CHECKOUT.py")

def exit():
    x.destroy()


#Labels
lb1=Label(x,text="Hospital Data Editor",font=('Microsoft Himalaya',50,"bold"),bg="white")
lb1.place(x=480,y=70)

lb2=Label(x,text="Doctors Data :",font=('Microsoft Himalaya',20,"bold"),bg="white")
lb2.place(x=400,y=170)

lb3=Label(x,text="Ambulance Data :",font=('Microsoft Himalaya',20,"bold"),bg="white")
lb3.place(x=400,y=270)

lb3=Label(x,text="Patient Data :",font=('Microsoft Himalaya',20,"bold"),bg="white")
lb3.place(x=400,y=370)

lb4=Label(x,text="Exit :",font=('Microsoft Himalaya',20,"bold"),bg="white")
lb4.place(x=400,y=470)

#Buttons
b1=ttk.Button(x,text="Add Doctor",command=adddoc)
b1.place(x=400,y=210)

b2=ttk.Button(x,text="Update Doctor",command=updatedoc)
b2.place(x=600,y=210)

b3=ttk.Button(x,text="Delete Doctor",command=deldoc)
b3.place(x=800,y=210)

b4=ttk.Button(x,text="Add Ambulance",command=addamb)
b4.place(x=400,y=310)

b5=ttk.Button(x,text="Update Ambulance",command=updateamb)
b5.place(x=600,y=310)

b6=ttk.Button(x,text="Delete Ambulance",command=delamb)
b6.place(x=800,y=310)

b7=ttk.Button(x,text="  Patient Checkin   ",command=pcheckin)
b7.place(x=400,y=410)

b8=ttk.Button(x,text="  Patient Checkout  ",command=pcheckout)
b8.place(x=600,y=410)

b9=ttk.Button(x,text="Exit",command=exit)
b9.place(x=400,y=510)

x.mainloop()
