from tkinter import *
from trips_available import available_trips
win = Tk()
win.geometry("1200x500")
win.title("Transport Seat Reservation Manager")
def button(name):
    name = Button(win,text=f"{name}:{available_trips[name].origin}→{available_trips[name].destination}",
                       background = "grey",
                       foreground="black",font=("Arial",30,"bold"),
                       relief= "raised",bd = 8,activebackground="lightgrey",
                       activeforeground="blue",padx=2000,pady=10)
    name.pack()

for i  in available_trips:
    button(i)
win.mainloop()