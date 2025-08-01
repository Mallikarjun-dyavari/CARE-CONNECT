from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry

d=ttkthemes.ThemedTk()
d.title("SEARCH PATIENT")
d.geometry('400x500+500+150')
d.resizable(0,0)
d.get_themes()
d.set_theme('breeze')

e=ttk.Entry(d,width=15)
e.place(x=250,y=62)

def search():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="hospital"
        )

    mycursor = mydb.cursor()
    keyvalue=e.get()
    mycursor.execute("Select id,name,age,gender,reason,date FROM patient WHERE id = %s",(keyvalue,))
    result = mycursor.fetchone()

    if result:
        e1.delete(0, END)
        e1.insert(0, result[0])
        e2.delete(0, END)
        e2.insert(0, result[1])
        e3.delete(0, END)
        e3.insert(0, result[2])
        e4.delete(0, END)
        e4.insert(0, result[3])
        e5.delete(0, END)
        e5.insert(0, result[4])
        cal.delete(0, END)
        cal.insert(0, result[5])
    else:
        e1.delete(0, END)
        e1.insert(0, "USER NOT FOUND")
        e2.delete(0, END)
        e2.insert(0, "USER NOT FOUND")
        e3.delete(0, END)
        e3.insert(0, "USER NOT FOUND")
        e4.delete(0, END)
        e4.insert(0, "USER NOT FOUND")
        e5.delete(0, END)
        e5.insert(0, "USER NOT FOUND")
        cal.delete(0, END)
        cal.insert(0, "USER NOT FOUND")
        messagebox.showerror("DATA HANDLER","USER DOESN'T EXIST",parent = d)
    mydb.close()
        

#Labels And Entry Boxes
lb=Label(d,text="Kindly Enter Patient ID \nTo Get Details",font=('Microsoft Himalaya',20,"bold"))
lb.place(x=30,y=50)

lb1=Label(d,text="Patient Id",font=('Microsoft Himalaya',20))
lb1.place(x=50,y=140)

lb2=Label(d,text="Patient Name",font=('Microsoft Himalaya',20))
lb2.place(x=50,y=180)

lb3=Label(d,text="Age",font=('Microsoft Himalaya',20))
lb3.place(x=50,y=220)

lb4=Label(d,text="Gender",font=('Microsoft Himalaya',20))
lb4.place(x=50,y=260)

lb5=Label(d,text="Reason",font=('Microsoft Himalaya',20))
lb5.place(x=50,y=300)

lb6=Label(d,text="Date",font=('Microsoft Himalaya',20))
lb6.place(x=50,y=340)

e1=ttk.Entry(d,width=15)
e1.place(x=190,y=140)

e2=ttk.Entry(d,width=15)
e2.place(x=190,y=180)

e3=ttk.Entry(d,width=15)
e3.place(x=190,y=220)

e4=ttk.Entry(d,width=15)
e4.place(x=190,y=260)

e5=ttk.Entry(d,width=15)
e5.place(x=190,y=300)

cal = DateEntry(d, width= 14)
cal.place(x=190,y=340)

b1=ttk.Button(d,text="Search",command=search)
b1.place(x=130,y=410)



d.mainloop()
