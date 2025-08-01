from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry
import re

h=ttkthemes.ThemedTk()
h.title("UPDATE DOCTOR AVAILABILITY")
h.geometry('900x700+150+80')
h.resizable(0,0)
h.get_themes()
h.set_theme('breeze')

def close():
    h.destroy()

  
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
    e1.place(x=200,y=110)

    e2=ttk.Entry(c,width=15)
    e2.place(x=200,y=150)
        
    e3=ttk.Entry(c,width=15)
    e3.place(x=200,y=190)

    e4=ttk.Entry(c,width=15)
    e4.place(x=200,y=230)

    e5=ttk.Entry(c,width=15)
    e5.place(x=200,y=270)

    e6=ttk.Entry(c, width= 15)
    e6.place(x=200,y=310)

    e7=ttk.Entry(c, width= 15)
    e7.place(x=200,y=350)

    e8=DateEntry(c, width= 13)
    e8.place(x=200,y=390)

    e9=ttk.Entry(c, width= 15)
    e9.place(x=200,y=430)

    def submit():
        messagebox.showinfo("SUBMIT", f"Appointment Is Scheduled For {e1.get()} at {e9.get()}")

    b1=ttk.Button(c,text="Sumbit", command=submit)
    b1.place(x=140,y=510)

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
    mycursor.execute(sql,(rowid,))
    result=mycursor.fetchone()
    selected = tree.selection()
    if result:
        e2.delete(0, END)
        e2.insert(0, result[1])
    else:
        e2.delete(0, END)
        e2.insert(0, "Please Select The Doctor")

    
        
    mydb.commit()
        
    c.mainloop()

scrollbarx=Scrollbar(h,orient=HORIZONTAL)
scrollbary=Scrollbar(h,orient=VERTICAL)
    
fr = Frame(h,bg="skyblue")
fr.place(x=0,y=80,width=880,height=520)

scrollbarx.place(x=0,y=600,width=880,height=22)
scrollbary.place(x=880,y=100,width=22,height=520)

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
        
lb1=Label(h,text="Care Connect Appointments",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=250,y=15)

b2=ttk.Button(h,text="Next",command=databox)
b2.place(x=380,y=640)

mycursor.execute("select * from doctor")
for row in mycursor.fetchall():
    tree.insert("","end",values=row)

h.mainloop()

