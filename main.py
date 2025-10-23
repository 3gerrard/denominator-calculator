from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Calculator")
root.config(bg="lightblue")
root.geometry("650x400")

img = Image.open("money.png")
img = img.resize((300, 300))
img = ImageTk.PhotoImage(img)

label = Label(root, image=img, bg="lightblue")
label.place(x=180, y=20)

label1 = Label(root, text="Hey user welcome to denomination calculator", bg="lightblue", font=("Arial", 16))
label1.place(relx=0.5, y=10, anchor=CENTER)

def msg():
    msgBox = messagebox.askyesno("ALERT", "Do you want to proceed?")
    if msgBox:
        topwin()

Button1 = Button(root, text="lets get started", bg="lightgreen", font=("Arial", 14), command=msg)
Button1.place(x=250, y=360)

def topwin():
    top = Toplevel()
    top.title("Denomination calculator")
    top.config(bg="lightyellow")
    top.geometry("600x400+50+50")

    label = Label(top, text="Enter the amount", bg="lightyellow", font=("Arial", 16))
    label.place(x=220, y=20)

    entry = Entry(top, font=("Arial", 14))
    entry.place(x=200, y=60)

    lbl = Label(top, text="Denominations will display here:", bg="lightyellow", font=("Arial", 14))
    lbl.place(x=160, y=100)

    notes = [200, 100, 50, 20, 10, 5, 2, 1]
    entries = {}

    for i, note in enumerate(notes):
        Label(top, text=str(note), bg="lightyellow", font=("Arial", 12)).place(x=200, y=140 + (i * 30))
        e = Entry(top, width=10)
        e.place(x=300, y=140 + (i * 30))
        entries[note] = e

    def calculate():
        try:
            amount = int(entry.get())
            for note in notes:
                num = amount // note
                amount = amount % note
                entries[note].delete(0, END)
                entries[note].insert(0, str(num))
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a valid integer amount")

    btn = Button(top, text="Calculate", bg="lightgreen", font=("Arial", 14), command=calculate)
    btn.place(x=240, y=380)

root.mainloop()
