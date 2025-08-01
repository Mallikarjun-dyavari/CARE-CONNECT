from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry

h=ttkthemes.ThemedTk()
h.title("UPDATE USER DATA")
h.geometry('800x600+150+80')
h.resizable(0,0)
h.get_themes()
h.set_theme('breeze')


def close():
    h.destroy()

  
mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="hospital"
        )
mycursor = mydb.cursor()


def databox():
    def updatedata():
        id = e1.get()
        new_name = e2.get()
        new_age = e3.get()
        new_gender = e4.get()
        new_reason = e5.get()
        new_date = cal.get()

        if id and new_name and new_age and new_gender and new_reason and new_date:
            queries = [
                ("UPDATE patient SET name = %s WHERE id = %s", (new_name, id)),
                ("UPDATE patient SET age = %s WHERE id = %s", (new_age, id)),
                ("UPDATE patient SET gender = %s WHERE id = %s", (new_gender, id)),
                ("UPDATE patient SET reason = %s WHERE id = %s", (new_reason, id)),
                ("UPDATE patient SET date = %s WHERE id = %s", (new_date, id)),
            ]

            try:
                for query, values in queries:
                    mycursor.execute(query, values)
                mydb.commit()
                messagebox.showinfo('Update User', 'Updated Successfully',parent=c)
                c.destroy()
            except mysql.connector.Error as err:
                messagebox.showerror('Update User', f'Update Failed: {err}')
        else:
            messagebox.showerror('Update User', 'Please fill in all fields',parent=c)

    c=ttkthemes.ThemedTk()
    c.title("UPDATE PATIENT")
    c.geometry('400x500+200+150')
    c.resizable(0,0)
    c.get_themes()
    c.set_theme('breeze')

        
    lbb=Label(c,text="ENTER DETAILS TO UPDATE",font=('Microsoft Himalaya',20,"bold"))
    lbb.place(x=60,y=70)

    lb1=Label(c,text="Patient Id",font=('Microsoft Himalaya',20))
    lb1.place(x=50,y=140)

    lb2=Label(c,text="Patient Name",font=('Microsoft Himalaya',20))
    lb2.place(x=50,y=180)

    lb3=Label(c,text="Age",font=('Microsoft Himalaya',20))
    lb3.place(x=50,y=220)

    lb4=Label(c,text="Gender",font=('Microsoft Himalaya',20))
    lb4.place(x=50,y=260)

    lb5=Label(c,text="Reason",font=('Microsoft Himalaya',20))
    lb5.place(x=50,y=300)

    lb6=Label(c,text="Date",font=('Microsoft Himalaya',20))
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

    cal = DateEntry(c, width= 14)
    cal.place(x=190,y=340)

    b1=ttk.Button(c,text="Update",command=updatedata)
    b1.place(x=130,y=410)

    mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="password",
            database="hospital"
            )
    mycursor = mydb.cursor()

    sql = "SELECT * FROM patient WHERE id = %s"
    selected=tree.selection()
    rowid=tree.item(selected,"values")[0]
    mycursor.execute(sql,(rowid,))
    result=mycursor.fetchone()
    if result:
        e1.insert(0,result[0])
        e2.insert(0, result[1])
        e3.insert(0, result[2])
        e4.insert(0, result[3])
        e5.insert(0, result[4])
        
    mydb.commit()
        
    c.mainloop()
        
scrollbarx=Scrollbar(h,orient=HORIZONTAL)
scrollbary=Scrollbar(h,orient=VERTICAL)
    
fr = Frame(h,bg="skyblue")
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


lb1=Label(h,text="Select The Data To Update",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=250,y=15)

b2=ttk.Button(h,text="Update Data",command=databox)
b2.place(x=350,y=540)

mycursor.execute("select * from patient")
for row in mycursor.fetchall():
    tree.insert("","end",values=row)

h.mainloop()

