import tkinter as tk
from time import strftime

root=tk.Tk()
root.title("Clock")
# root.geometry("400x200")

def time():
    string=strftime('%H:%M:%S \n %D')
    label.config(text=string)
    label.after(1000,time)

label=tk.Label(root,font=('DS-Digital',40,'bold'),background='black',foreground='#00ff00')
label.pack(expand=True)

time()

root.mainloop()