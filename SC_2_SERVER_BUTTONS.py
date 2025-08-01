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

bg=PhotoImage(file="bgimg2.png")
bglabel=Label(main,image=bg)
bglabel.pack()

def public():
    os.system("SC_3_PUBLIC_SERVER.py")    

def private():
    os.system("SC_4_SIGN_UP.py")
    main.destroy()
    
b1= ttk.Button(main,text="Public Server",command=public)
b1.place(x=380,y=175)

b1= ttk.Button(main,text="Private Server",command=private)
b1.place(x=380,y=435)

main.mainloop()






  
