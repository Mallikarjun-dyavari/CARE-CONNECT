from tkinter import*
import ttkthemes
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry

h=ttkthemes.ThemedTk()
h.title("UPDATE DOCTOR AVAILABILITY")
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
        database="doctorsavailable"
        )
mycursor = mydb.cursor()


def databox():
    def updatedata():
        id = e1.get()
        new_name = e2.get()
        new_specialization= e3.get()
        new_experience = e4.get()
        new_education = e5.get()
        new_available = e6.get()

        if id and new_name and new_specialization and new_experience and new_education and new_available:
            queries = [
                ("UPDATE doctor SET name = %s WHERE id = %s", (new_name, id)),
                ("UPDATE doctor SET specialization = %s WHERE id = %s", (new_specialization, id)),
                ("UPDATE doctor SET experience = %s WHERE id = %s", (new_experience, id)),
                ("UPDATE doctor SET education = %s WHERE id = %s", (new_education, id)),
                ("UPDATE doctor SET available = %s WHERE id = %s", (new_available, id)),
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
    c.title("UPDATE DOCTOR AVAILABILITY")
    c.geometry('400x500+200+150')
    c.resizable(0,0)
    c.get_themes()
    c.set_theme('breeze')

        
    lbb=Label(c,text="ENTER DETAILS TO UPDATE",font=('Microsoft Himalaya',20,"bold"))
    lbb.place(x=60,y=70)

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

    lb6=Label(c,text="Available On",font=('Microsoft Himalaya',20))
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

    e6=ttk.Entry(c, width= 14)
    e6.place(x=190,y=340)

    b1=ttk.Button(c,text="Update",command=updatedata)
    b1.place(x=130,y=410)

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
    if result:
        e1.insert(0,result[0])
        e2.insert(0, result[1])
        e3.insert(0, result[2])
        e4.insert(0, result[3])
        e5.insert(0, result[4])
        e6.insert(0, result[5])
        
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



lb1=Label(h,text="Select The Data To Update",font=('Microsoft Himalaya',30,"bold"))
lb1.place(x=250,y=15)

b2=ttk.Button(h,text="Update Data",command=databox)
b2.place(x=350,y=540)

mycursor.execute("select * from doctor")
for row in mycursor.fetchall():
    tree.insert("","end",values=row)

h.mainloop()

