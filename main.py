from tkinter import *

window = Tk()
window.geometry("100x100")
window.title("Event handler")

def keypressed(event):
    "The key pressed is:  "
    print(event.char)

window.bind("<Key>", keypressed)

def handleclick(event):
    print("\n the button was clicked!!!!")

button = Button(text="CLick meee!!!!!")

window.bind("<Button-1>", handleclick)
button.pack()

window.mainloop()