import mysql.connector as mysql
import tkinter as tk
import tkinter.messagebox as msg
import ttkbootstrap

con = mysql.connect(host="localhost",
                    user="root",
                    password="admin",
                    database="library")


font1 = 'Comic sans', 28
font2 = 'Comic sans', 16

def submit():
    print("button is pressed")
    password = Entry1.get()
    password = "tushar016"
    print(password)
    if password == "tushar016":
        print("correct")
        myframe.grid_forget()
        mainframe.grid(row=0, column=0)
    else:
        print("incorrect")

def choice(inp):
    print(inp)
    myframe.grid_forget()
    addbookframe.grid_forget()
    issuebframe.grid_forget()
    submitbframe.grid_forget()
    delbframe.grid_forget()
    displframe.grid_forget()
    mainframe.grid_forget()
    viewbook.grid_forget()

    if inp == 1:
        addbookframe.grid(sticky='news')
    if inp == 2:
        issuebframe.grid(sticky='news')
    if inp == 3:
        submitbframe.grid(sticky='news')
    if inp == 4:
        delbframe.grid(sticky='news')
    if inp == 5:
        displframe.grid(sticky='news')
        disp()
    if inp == 6:
        viewbook.grid(sticky='news')
        issub()
    if inp == 7:
        mainframe.grid(sticky='news')

def addbb():
    e2 = Entry2.get()
    e3 = Entry3.get()
    e4 = Entry4.get()
    e5 = Entry5.get()

    print(e2, e3, e4, e5)
    data = (e2, e3, e4, e5)
    sql = "insert into books values(%s,%s,%s,%s)"
    c = con.cursor()
    c.execute(sql, data)
    con.commit()
    msg.showinfo('BOOK ADDED', "BOOK ADDED SUCECCFULLY")

def disp():
    a = "select * from books"
    c = con.cursor()
    c.execute(a)
    myresult = c.fetchall()
    for i, j in enumerate(['BOOK NAME', "BOOK CODE", "TOTAL", "SUBJECT"]):
        sticky_val= ''
        if i == 0:
            sticky_val = 'e'
        if i == 3:
            sticky_val = 'w'
        tk.Label(displframe, text=j,font=font2).grid(row=1, column=i,sticky=sticky_val,padx=10,pady=10)

    for i, j in enumerate(myresult):  #type: ignore
        sticky_val= ''
        for z, j_ in enumerate(j):
            sticky_val= ''
            if z == 0:
                sticky_val = 'e'
            if z == 3:
                sticky_val = 'w'
            tk.Label(displframe, text=str(j_),font=font2).grid(row=i + 2, column=z,sticky=sticky_val,padx=10,pady=10)

def issub():
    a = "select * from issue"
    c = con.cursor()
    c.execute(a)
    myresult = c.fetchall()
    for i, j in enumerate(['NAME', "REG.NO", "BOOK CODE", "DATE"]):
        sticky_val= ''
        if i == 0:
            sticky_val = 'e'
        if i == 3:
            sticky_val = 'w'
        tk.Label(viewbook, text=j,font=font2).grid(row=1, column=i,padx=10,pady=10,sticky=sticky_val)

    for i, j in enumerate(myresult):  #type: ignore
        sticky_val= ''
        for z, j_ in enumerate(j):
            sticky_val= ''
            if z == 0:
                sticky_val = 'e'
            if z == 3:
                sticky_val = 'w'
            tk.Label(viewbook, text=str(j_),font=font2).grid(row=i + 2, column=z,padx=10,pady=10,sticky=sticky_val)

def issbp():
    e6 = Entry6.get()
    e7 = Entry7.get()
    e8 = Entry8.get()
    e9 = Entry9.get()
    a = "insert into issue values(%s,%s,%s,%s)"
    data = (e6, e7, e8, e9)
    c = con.cursor()
    c.execute(a, data)
    con.commit()
    msg.showinfo(f"Book issued to : {e6}", f"Book issued to : {e6}")

def submitb():
    e10 = Entry10.get()
    e11 = Entry11.get()
    e12 = Entry12.get()
    e13 = Entry13.get()

    a = "delete from issue where regno=%s and bcode=%s"
    data = (e11, e12)
    c = con.cursor()
    try:
        c.execute(a, data)
        con.commit()
        msg.showinfo(f"Book submitted from : " + e10,
                     "Book submitted from : " + e10)
    except:
        msg.showerror('Error', "error")

def dbook():
    e14 = Entry14.get()
    c = con.cursor()
    c.execute(f"delete from books where BCODE = {e14}")
    con.commit()
    msg.showinfo(f'BOOK {e14} DELETED SUCESSFULLY',
                 f'BOOK {e14} DELETED SUCESSFULLY')

root = ttkbootstrap.Window(themename='vapor')
root.title("LIBRARY MANAGER")
root.geometry("650x500")

root.columnconfigure(0,weight=1)
root.rowconfigure(0,weight=1)

myframe = tk.Frame(master=root)
myframe.rowconfigure((0,2),weight=1)
myframe.columnconfigure((0,1),weight=1)
myframe.grid(sticky='news')

label1 = tk.Label(myframe, text="LIBRARY MANAGER",font=font1)
label1.grid(columnspan=2,padx=10,pady=10,sticky='s')

label2 = tk.Label(myframe, text="PASSWORD",font=font2)
label2.grid(padx=10,pady=10,sticky='e')

Entry1 = tk.Entry(myframe,show="*",font=font2)
Entry1.grid(row=1, column=1,padx=10,pady=10,sticky='w')

button1 = tk.Button(myframe, text="SUBMIT", command=submit,font=font2)
button1.grid(columnspan=2,padx=10,pady=10,sticky='n')


#mainframe
mainframe = tk.Frame(master=root)
mainframe.rowconfigure((0,2),weight=1)
mainframe.columnconfigure((0,1),weight=1)

button2 = tk.Button(mainframe, text="ADD BOOK", command=lambda: choice(1),font=font2,width=15)
button2.grid(padx=10,pady=10,sticky='es')

button3 = tk.Button(mainframe, text="ISSUE BOOK", command=lambda: choice(2),font=font2,width=15)
button3.grid(row=0,column=1,padx=10,pady=10,sticky='ws')

button4 = tk.Button(mainframe, text="SUBMIT BOOK", command=lambda: choice(3),font=font2,width=15)
button4.grid(padx=10,pady=10,sticky='e')

button5 = tk.Button(mainframe, text="DELETE BOOK", command=lambda: choice(4),font=font2,width=15)
button5.grid(row=1,column=1,padx=10,pady=10,sticky='w')

button6 = tk.Button(mainframe, text="DISPLAY BOOKS", command=lambda: choice(5),font=font2,width=15)
button6.grid(padx=10,pady=10,sticky='en')

button7 = tk.Button(mainframe, text="ISSUED BOOKS", command=lambda: choice(6),font=font2,width=15)
button7.grid(row=2,column=1,padx=10,pady=10,sticky='wn')

# add book

addbookframe = tk.Frame(master=root)
addbookframe.rowconfigure((0,6),weight=1)
addbookframe.columnconfigure((0,1),weight=1)


label3 = tk.Label(addbookframe, text="ADD BOOK", font=font1)
label3.grid(columnspan=2,padx=10,pady=10,sticky='s')

label4 = tk.Label(addbookframe, text="BOOK NAME",font=font2)
label4.grid(padx=10,pady=10,sticky='e')

Entry2 = tk.Entry(addbookframe,font=font2)
Entry2.grid(row=1, column=1,padx=10,pady=10,sticky='w')

label5 = tk.Label(addbookframe, text="BOOK CODE",font=font2)
label5.grid(padx=10,pady=10,sticky='e')

Entry3 = tk.Entry(addbookframe,font=font2)
Entry3.grid(row=2, column=1,padx=10,pady=10,sticky='w')

label6 = tk.Label(addbookframe, text="TOTAL BOOKS",font=font2)
label6.grid(padx=10,pady=10,sticky='e')

Entry4 = tk.Entry(addbookframe,font=font2)
Entry4.grid(row=3, column=1,padx=10,pady=10,sticky='w')

label7 = tk.Label(addbookframe, text="SUBJECT",font=font2)
label7.grid(padx=10,pady=10,sticky='e')

Entry5 = tk.Entry(addbookframe,font=font2)
Entry5.grid(row=4, column=1,padx=10,pady=10,sticky='w')

button7 = tk.Button(addbookframe, text="SUBMIT", command=addbb,width=15,font=font2)
button7.grid(columnspan=2,padx=10,pady=10)

button11=tk.Button(addbookframe,text="Back",command=lambda : choice(7),width=15,font=font2)
button11.grid(columnspan=2,padx=10,pady=10,sticky='n')


#  issueb


issuebframe = tk.Frame(master=root)
issuebframe.rowconfigure((0,6),weight=1)
issuebframe.columnconfigure((0,1),weight=1)

label8 = tk.Label(issuebframe, text="ISSUE BOOK", font=font1)
label8.grid(columnspan=2,sticky='s',padx=10,pady=10)


label9 = tk.Label(issuebframe, text="NAME",font=font2)
label9.grid(sticky='e',padx=10,pady=10)

Entry6 = tk.Entry(issuebframe,font=font2)
Entry6.grid(row=1, column=1,sticky='w',padx=10,pady=10)

label10 = tk.Label(issuebframe, text="REG. NO",font=font2)
label10.grid(sticky='e',padx=10,pady=10)

Entry7 = tk.Entry(issuebframe,font=font2)
Entry7.grid(row=2, column=1,sticky='w',padx=10,pady=10)

label11 = tk.Label(issuebframe, text="BOOK CODE",font=font2)
label11.grid(sticky='e',padx=10,pady=10)  

Entry8 = tk.Entry(issuebframe,font=font2)
Entry8.grid(row=3, column=1,sticky='w',padx=10,pady=10)

label12 = tk.Label(issuebframe, text="DATE",font=font2)
label12.grid(sticky='e',padx=10,pady=10)

Entry9 = tk.Entry(issuebframe,font=font2)
Entry9.grid(row=4, column=1,sticky='w',padx=10,pady=10)

button8 = tk.Button(issuebframe, text="SUBMIT", command=issbp,font=font2,width=15)
button8.grid(columnspan=2,padx=10,pady=10)

button12=tk.Button(issuebframe,text="Back",command=lambda : choice(7),font=font2,width=15)
button12.grid(columnspan=2,sticky='n',padx=10,pady=10)

# submitb

submitbframe = tk.Frame(master=root)
submitbframe.rowconfigure((0,6),weight=1)
submitbframe.columnconfigure((0,1),weight=1)

label13 = tk.Label(submitbframe, text="SUBMIT BOOK", font=font1)
label13.grid(columnspan=2,sticky='s')

label14 = tk.Label(submitbframe, text="NAME",font=font2)
label14.grid(padx=10,pady=10,sticky='e')

Entry10 = tk.Entry(submitbframe,font=font2)
Entry10.grid(row=1, column=1,padx=10,pady=10,sticky='w')

label15 = tk.Label(submitbframe, text="REG NO",font=font2)
label15.grid(padx=10,pady=10,sticky='e')

Entry11 = tk.Entry(submitbframe,font=font2)
Entry11.grid(row=2, column=1,padx=10,pady=10,sticky='w')

label16 = tk.Label(submitbframe, text="BOOK CODE",font=font2)
label16.grid(padx=10,pady=10,sticky='e')

Entry12 = tk.Entry(submitbframe,font=font2)
Entry12.grid(row=3, column=1,padx=10,pady=10,sticky='w')

label17 = tk.Label(submitbframe, text="DATE",font=font2)
label17.grid(padx=10,pady=10,sticky='e')

Entry13 = tk.Entry(submitbframe,font=font2)
Entry13.grid(row=4, column=1,padx=10,pady=10,sticky='w')

button9 = tk.Button(submitbframe, text="SUBMIT", command=submitb,font=font2,width=15)
button9.grid(columnspan=2,padx=10,pady=10)

button13=tk.Button(submitbframe,text="Back",command=lambda : choice(7),font=font2,width=15)
button13.grid(columnspan=2,padx=10,pady=10,sticky='n')

# delbook

delbframe = tk.Frame(master=root)
delbframe.rowconfigure((0,3),weight=1)
delbframe.columnconfigure((0,1),weight=1)

label18 = tk.Label(delbframe, text="DELETE BOOK", font=font1)
label18.grid(columnspan=2,sticky='s',padx=10,pady=10)

label19 = tk.Label(delbframe, text="BOOK CODE",font=font2)
label19.grid(sticky='e',padx=10,pady=10)

Entry14 = tk.Entry(delbframe,font=font2)
Entry14.grid(row=1, column=1,sticky='w',padx=10,pady=10)

button10 = tk.Button(delbframe, text="DELETE", command=dbook,font=font2,width=15)
button10.grid(columnspan=2,padx=10,pady=10)

button14=tk.Button(delbframe,text="Back",command=lambda : choice(7),font=font2,width=15)
button14.grid(columnspan=2,sticky='n',padx=10,pady=10)

# display book

displframe = tk.Frame(master=root)
displframe.rowconfigure((0,100),weight=1)
displframe.columnconfigure((0,3),weight=1)

tk.Label(displframe, text='ALL BOOKS',font=font1,padx=10,pady=10).grid(columnspan=4,sticky='s')

button15=tk.Button(displframe,text="Back",command=lambda : choice(7),font=font2,width=15)
button15.grid(row=100,columnspan=4,sticky='n',padx=10,pady=10)

# issued books

viewbook = tk.Frame(master=root)
viewbook.rowconfigure((0,100),weight=1)
viewbook.columnconfigure((0,3),weight=1)


tk.Label(viewbook, text='ALL BOOKS',font=font1,padx=10,pady=10).grid(columnspan=4,sticky='s')


button17=tk.Button(viewbook,text="Back",command=lambda : choice(7),font=font2,width=15)
button17.grid(row=100,columnspan=4,sticky='n',padx=10,pady=10)

root.mainloop()