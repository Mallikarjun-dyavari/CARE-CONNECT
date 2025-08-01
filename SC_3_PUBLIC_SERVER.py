from tkinter import*
from tkinter import messagebox
import ttkthemes
from tkinter import ttk
import os


a=ttkthemes.ThemedTk()
a.title("CARE CONNECT")
a.geometry('1010x780+210+20') 
a.resizable(0,0)
a.get_themes()
a.set_theme('breeze')

bg=PhotoImage(file="bgimg3.png")
bglabel=Label(a,image=bg)
bglabel.pack()

def gencheckup():
    os.system("SC_15_GENERAL_CHECKUP.py")
def emergency():
    os.system("SC_16_EMERGENCY_SERVICES.py")
def ambulance():
    os.system("SC_17_AMBULANCE_AVAILABILTY.py")
def docavail():
    os.system("SC_18_DOCTOR_AVAILABILITY.py")
def exit():
    a.destroy()

#Labels


lb2=Label(a,text="General Services :",font=('Microsoft Himalaya',20,"bold"),bg="white")
lb2.place(x=100,y=220)

lb3=Label(a,text="Emergency Services :",font=('Microsoft Himalaya',20,"bold"),bg="white")
lb3.place(x=100,y=320)

#Buttons
b1=ttk.Button(a,text=" General Checkup  ",command=gencheckup)
b1.place(x=100,y=250)

b2=ttk.Button(a,text="Emergency Services",command=emergency)
b2.place(x=100,y=350)

b3=ttk.Button(a,text="Ambulance Services",command=ambulance)
b3.place(x=300,y=350)

b4=ttk.Button(a,text="  Doctor Availability  ",command=docavail)
b4.place(x=300,y=250)

b7=ttk.Button(a,text="Exit",command=exit)
b7.place(x=230,y=430)

a.mainloop()
