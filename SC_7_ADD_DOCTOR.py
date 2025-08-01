from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox


c=ttkthemes.ThemedTk()
c.title("DOCTOR AVAILABILITY")
c.geometry('400x500+500+150')
c.resizable(0,0)
c.get_themes()
c.set_theme('breeze')


def add():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="doctorsavailable"
        )

    mycursor = mydb.cursor()
    sql = "INSERT INTO doctor (id,name,specialization,experience,education,available) VALUES (%s, %s, %s, %s, %s, %s)"
    val = (str(e1.get()), str(e2.get()), str(e3.get()), str(e4.get()), str(e5.get()), str(e6.get()))
    mycursor.execute(sql, val)
    mydb.commit()
    messagebox.showinfo("New User","Details Added Successfully")
    c.destroy()
    

#Labels And Entry Boxes
lb=Label(c,text="DOCTOR",font=('Microsoft Himalaya',20,"bold"))
lb.place(x=150,y=50)

lbb=Label(c,text="AVAILABILTY",font=('Microsoft Himalaya',30,"bold"))
lbb.place(x=100,y=70)

lb1=Label(c,text="Reg. Id",font=('Microsoft Himalaya',20))
lb1.place(x=50,y=140)

lb2=Label(c,text="Doctor Name",font=('Microsoft Himalaya',20))
lb2.place(x=50,y=180)

lb3=Label(c,text="Specialization",font=('Microsoft Himalaya',20))
lb3.place(x=50,y=220)

lb4=Label(c,text="Experience",font=('Microsoft Himalaya',20))
lb4.place(x=50,y=260)

lb5=Label(c,text="Education",font=('Microsoft Himalaya',20))
lb5.place(x=50,y=300)

lb6=Label(c,text="Available In",font=('Microsoft Himalaya',20))
lb6.place(x=50,y=340)

e1=ttk.Entry(c,width=15)
e1.place(x=190,y=140)

e2=ttk.Entry(c,width=15)
e2.place(x=190,y=180)

e3=ttk.Entry(c,width=15)
e3.place(x=190,y=220)

e4=ttk.Entry(c,width=15)
e4.place(x=190,y=260)

e5=ttk.Entry(c,width=15)
e5.place(x=190,y=300)

e6 = ttk.Entry(c, width= 15)
e6.place(x=190,y=340)

b1=ttk.Button(c,text="Submit",command=add)
b1.place(x=130,y=410)



c.mainloop()
