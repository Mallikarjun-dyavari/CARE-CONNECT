from tkinter import*
from tkinter import messagebox
import ttkthemes
from tkinter import ttk
import os
import mysql.connector


main=ttkthemes.ThemedTk()
main.title("CARE CONNECT")
main.geometry('1180x664+130+100') 
main.resizable(0,0)
main.get_themes()
main.set_theme('breeze')

bg=PhotoImage(file="bgimg1.png")
bglabel=Label(main,image=bg)
bglabel.pack()

lb1=Label(main,text="© 2023 Care Connect Hopitals",font=('Microsoft Himalaya',20),bg="white")
lb1.place(x=500,y=640)

def next():
    os.system("SC_2_SERVER_BUTTONS.py")
    
b1= ttk.Button(main,text="Continue",command=next)
b1.place(x=500,y=430)

main.mainloop()






  
