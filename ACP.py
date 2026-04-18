from tkinter import *
from datetime import date

root = Tk()
root.title("Age Calculator App")
root.geometry("400x400")

# Frame
frame = Frame(master=root, height=250, width=360, bg="#d0efff")
frame.place(x=20, y=20)

# Labels and entries (placed inside the frame)
lbl_name = Label(frame, text="Name", bg="#3895D3", fg="white", width=12)
lbl_name.place(x=20, y=20)
name_entry = Entry(frame)
name_entry.place(x=150, y=20)

lbl_day = Label(frame, text="Day", bg="#3895D3", fg="white", width=12)
lbl_day.place(x=20, y=70)
day_entry = Entry(frame)
day_entry.place(x=150, y=70)

lbl_month = Label(frame, text="Month", bg="#3895D3", fg="white", width=12)
lbl_month.place(x=20, y=120)
month_entry = Entry(frame)
month_entry.place(x=150, y=120)

lbl_year = Label(frame, text="Year", bg="#3895D3", fg="white", width=12)
lbl_year.place(x=20, y=170)
year_entry = Entry(frame)
year_entry.place(x=150, y=170)

# Output label
result_label = Label(root, text="", bg="#BEBEBE", fg="black", width=30, height=2)
result_label.place(x=20, y=320)

# Function to calculate age
def calculate_age():
    day = int(day_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())
    dob = date(year, month, day)
    today = date.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    result_label.config(text=f"{name_entry.get()}, your age is: {age} years")

# Button
btn = Button(root, text="Calculate Age", command=calculate_age, bg="red", fg="white")
btn.place(x=130, y=260)

root.mainloop()
