from tkinter import *

root = Tk()
root.title('Login App')
root.geometry('400x400')

frame = Frame(master=root, height=200, width=360, bg='white')


lb1 = Label(frame, text = "Full Name", bg='white', fg='black')
lb2 = Label(frame, text = "Email ID", bg='white', fg='black')
lb3 = Label(frame, text = "Enter Password", bg='white', fg='black')

name_entry = Entry(frame)
email_entry = Entry(frame)
password_entry = Entry(frame, show="*")

def display():
    name = name_entry.get()
    greet = "Hey "+name
    message = " Congratulations for your new account"
    textbox.insert(END, greet)
    textbox.insert(END, message)

textbox = Text(bg="gray", fg='black')

btn = Button(text = "Create Account", command=display, bg='red')

frame.place(x = 20, y = 0)
lb1.place(x = 20, y = 20)
name_entry.place(x = 150, y = 20)
lb2.place(x = 20, y = 80)
email_entry.place(x = 150, y = 80)
lb3.place(x = 20, y = 140)
password_entry.place(x = 150, y = 140)
btn.place(x = 130, y = 210)
textbox.place(y = 250)

root.mainloop()