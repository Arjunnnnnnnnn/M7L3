from tkinter import *
from tkinter import messagebox

a=Tk()
a.geometry('400x300')
a.title('program of ARJUN')
def handle_keypress(event):
    print(event.char)
a.bind('<Key>', handle_keypress)
def handle_click(event):
    print('BUTTON WAS CLICKED!!')

b1=Button(a, text='Click Here')
b1.place(x=140, y=100)
b1.bind('<Button-1>', handle_click)

def display():
    messagebox.showinfo('IMPORTANT INFORMATION', 'ARJUN IS VERY SMART')

b2=Button(a, text='Click for SECRET knowledge', command=display)
b2.place(x=120, y=50)

a.mainloop()
