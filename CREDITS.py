from tkinter import*
import ttkthemes
from tkinter import ttk
from tkinter import messagebox
import webbrowser


i=ttkthemes.ThemedTk()
i.title("CREDITS")
i.geometry('350x200+150+200')
i.resizable(0,0)
i.get_themes()
i.set_theme('breeze')

def insta():
    iurl="https://instagram.com/me_sathwik?igshid=MzMyNGUyNmU2YQ=="
    webbrowser.open(iurl)

def linkedin():
    lurl="https://www.linkedin.com/in/sathwik-gangapuram-346092275?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app"
    webbrowser.open(lurl)

lb1=Label(i,text="Social Media Handles",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=50,y=30)


b1=ttk.Button(i,text="Instagram",command=insta)
b1.place(x=60,y=110)

b2=ttk.Button(i,text="LinkedIn",command=linkedin)
b2.place(x=200,y=110)

i.mainloop()
