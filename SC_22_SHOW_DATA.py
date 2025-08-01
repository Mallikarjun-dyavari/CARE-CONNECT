from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry

f=ttkthemes.ThemedTk()
f.title("TOTAL USER DATA")
f.geometry('800x600+150+80')
f.resizable(0,0)
f.get_themes()
f.set_theme('breeze')

def close():
    f.destroy()

def total():
    global data
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="hospital"
        )
    
    mycursor = mydb.cursor()
    sql = "select * from patient"
    mycursor.execute(sql)
    data = mycursor.fetchall()
    for row in data:
        tree.insert("","end",values=row)

scrollbarx=Scrollbar(f,orient=HORIZONTAL)
scrollbary=Scrollbar(f,orient=VERTICAL)
    
fr = Frame(f,bg="skyblue")
fr.place(x=0,y=80,width=780,height=420)

scrollbarx.place(x=0,y=500,width=780,height=22)
scrollbary.place(x=780,y=100,width=22,height=420)

tree = ttk.Treeview(fr)
tree.pack(fill=BOTH,expand=1)
tree.configure(yscrollcommand=scrollbary.set, xscrollcommand=scrollbarx.set)

scrollbary.configure(command=tree.yview)
scrollbarx.configure(command=tree.xview)

tree.configure(columns=("Id","Name","Age","Gender","Reason","Date"))
tree.heading("#0",text="S.No",anchor=W)
tree.heading("Id",text="Id",anchor=W)
tree.heading("Name",text="Name",anchor=W)
tree.heading("Age",text="Age",anchor=W)
tree.heading("Gender",text="Gender",anchor=W)
tree.heading("Reason",text="Reason",anchor=W)
tree.heading("Date",text="Date",anchor=W)

tree.column("#0",stretch=NO,minwidth=20,width=0)
tree.column("#1",stretch=NO,minwidth=20,width=150)
tree.column("#2",stretch=NO,minwidth=20,width=150)
tree.column("#3",stretch=NO,minwidth=20,width=150)
tree.column("#4",stretch=NO,minwidth=20,width=150)
tree.column("#5",stretch=NO,minwidth=20,width=150)
tree.column("#6",stretch=NO,minwidth=20,width=150)


lb1=Label(f,text="Total Data",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=350,y=5)

b1=ttk.Button(f,text="Exit",command=close)
b1.place(x=470,y=540)

b2=ttk.Button(f,text="Show Data",command=total)
b2.place(x=270,y=540)

f.mainloop()

