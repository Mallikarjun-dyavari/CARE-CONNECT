from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry

g=ttkthemes.ThemedTk()
g.title("TOTAL DOCTOR DATA")
g.geometry('800x600+150+80')
g.resizable(0,0)
g.get_themes()
g.set_theme('breeze')

  
mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="doctorsavailable"
        )
mycursor = mydb.cursor()

scrollbarx=Scrollbar(g,orient=HORIZONTAL)
scrollbary=Scrollbar(g,orient=VERTICAL)
    
fr = Frame(g,bg="skyblue")
fr.place(x=0,y=80,width=780,height=420)

scrollbarx.place(x=0,y=500,width=780,height=22)
scrollbary.place(x=780,y=100,width=22,height=420)

tree = ttk.Treeview(fr)
tree.pack(fill=BOTH,expand=1)
tree.configure(yscrollcommand=scrollbary.set, xscrollcommand=scrollbarx.set)

scrollbary.configure(command=tree.yview)
scrollbarx.configure(command=tree.xview)

tree.configure(columns=("Reg. Id","Doctor Name","Specialization","Experience","Education","Available In"))
tree.heading("#0",text="S.No",anchor=W)
tree.heading("Reg. Id",text="Id",anchor=W)
tree.heading("Doctor Name",text="Name",anchor=W)
tree.heading("Specialization",text="Age",anchor=W)
tree.heading("Experience",text="Gender",anchor=W)
tree.heading("Education",text="Reason",anchor=W)
tree.heading("Available In",text="Date",anchor=W)

tree.column("#0",stretch=NO,minwidth=20,width=0)
tree.column("#1",stretch=NO,minwidth=20,width=150)
tree.column("#2",stretch=NO,minwidth=20,width=150)
tree.column("#3",stretch=NO,minwidth=20,width=150)
tree.column("#4",stretch=NO,minwidth=20,width=150)
tree.column("#5",stretch=NO,minwidth=20,width=150)
tree.column("#6",stretch=NO,minwidth=20,width=150)


lb1=Label(g,text="Select The Data To Delete",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=250,y=5)

def delbox():
    g1=ttkthemes.ThemedTk()
    g1.title("DELETE DATA")
    g1.geometry('250x130+400+300')
    g1.resizable(0,0)
    g1.get_themes()
    g1.set_theme('breeze')

    lbg1=Label(g1,text="Do You Want To Delete The Data?",font=('Microsoft Himalaya',18))
    lbg1.place(x=10,y=25)

    def delete():
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="password",
            database="doctorsavailable"
            )
        mycursor = mydb.cursor()
        selected=tree.selection()
        if selected:
            rowid=tree.item(selected,"values")[0]
            deleted="DELETE FROM doctor Where id=%s"
            mycursor.execute(deleted,(rowid,))
            mydb.commit()
            tree.delete(selected)
            messagebox.showinfo("Delete Data","Data Deleted Successfully",parent = g)
        else:
            messagebox.showerror("Delete Data","Select The Data To Delete",parent = g)
        g1.destroy()

    b1g1=ttk.Button(g1,text="Yes",command=delete)
    b1g1.place(x=20,y=70)

    def close():
        g1.destroy()

    b2g1=ttk.Button(g1,text="Cancel",command=close)
    b2g1.place(x=130,y=70)

    g1.mainloop()

    
b2=ttk.Button(g,text="Delete Data",command=delbox)
b2.place(x=350,y=540)

mycursor.execute("select * from doctor")
for row in mycursor.fetchall():
    tree.insert("","end",values=row)

g.mainloop()

