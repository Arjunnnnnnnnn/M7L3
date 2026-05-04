from tkinter import *
from tkinter import messagebox
a=Tk()
a.geometry('400x300')
a.title('virus program')

def display():
    messagebox.showwarning('ALERT', 'VIRUS DETECTED ON SCANNING')

b=Button(a, text='Scan for virus', bg='cyan', command=display)
b.place(x=150, y=150)
a.mainloop()