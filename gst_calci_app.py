
from tkinter import *

root = Tk()
root.title("GST Calculator")
root.geometry("800x600+300+30")
root.resizable(False, False)
root.configure(bg="#EAF3F8")

f = ("Arial", 22)
fh = ("Arial", 30, "bold")

# Main frame
frame = Frame(root, bg="white", padx=40, pady=30)
frame.pack(expand=True)

# Header
lab_header = Label(
    frame,
    text="GST Calculator",
    font=fh,
    bg="white",
    fg="#163A5F"
)
lab_header.grid(row=0, column=0, columnspan=2, pady=25)

# Amount
lab_amt = Label(
    frame,
    text="Enter Amount",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_amt.grid(row=1, column=0, padx=15, pady=15, sticky="w")

ent_amt = Entry(
    frame,
    font=f,
    width=15,
    bg="#F1F6FA",
    fg="#222222",
    relief="solid",
    bd=1
)
ent_amt.grid(row=1, column=1, padx=15, pady=15)

# GST Percentage
lab_gst = Label(
    frame,
    text="GST Percentage (%)",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_gst.grid(row=2, column=0, padx=15, pady=15, sticky="w")

ent_gst = Entry(
    frame,
    font=f,
    width=15,
    bg="#F1F6FA",
    fg="#222222",
    relief="solid",
    bd=1
)
ent_gst.grid(row=2, column=1, padx=15, pady=15)


def find():
    try:
        amt = float(ent_amt.get())
    except ValueError:
        lab_msg.configure(text="Amount must be a number", fg="red")
        return

    if amt < 10:
        lab_msg.configure(text="Minimum amount should be 10", fg="red")
        return

    try:
        gst = float(ent_gst.get())
    except ValueError:
        lab_msg.configure(text="GST must be a number", fg="red")
        return

    if gst < 0 or gst > 100:
        lab_msg.configure(text="GST must be between 0 and 100", fg="red")
        return

    fa = amt + (amt * (gst / 100))

    msg = "Total Amount including GST = " + str(round(fa, 2))
    lab_msg.configure(text=msg, fg="#16803C")


# Calculate button
btn_find = Button(
    frame,
    text="Calculate GST",
    font=f,
    command=find,
    bg="#2878B5",
    fg="white",
    activebackground="#163A5F",
    activeforeground="white",
    relief="flat",
    padx=20,
    pady=8,
    cursor="hand2"
)
btn_find.grid(row=3, column=0, columnspan=2, pady=25)

# Result
lab_msg = Label(
    frame,
    text="",
    font=("Arial", 18, "bold"),
    bg="white"
)
lab_msg.grid(row=4, column=0, columnspan=2, pady=15)

root.mainloop()
