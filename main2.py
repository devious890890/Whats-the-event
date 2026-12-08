from tkinter import*
from tkinter import messagebox

window = Tk()
window.geometry("200x200")
window.title("Virus scan")

def message():
    messagebox.showwarning("Alert","STOP VIRUS DETECTED!!!!")

button = Button(window, text="Virus scan", command=message)
button.place(x="40", y="80")

window.mainloop()