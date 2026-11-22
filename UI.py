
from tkinter import *
from trips_available import available_trips
from trip import Trip
win = Tk()
win.geometry("1200x500")
win.title("Transport Seat Reservation Manager")
win.config(bg="lightgrey")


def clear_window():
    for widget in win.winfo_children():#loops through widgets
        widget.destroy()#destroys them





def button(trip_id):
    btn = Button(win,text=f"{trip_id}:{available_trips[trip_id].origin}→{available_trips[trip_id].destination}",
                       background = "grey",
                       foreground="black",font=("Arial",30,"bold"),
                       relief= "raised",bd = 8,activebackground="lightgrey",
                       activeforeground="blue",padx=0,pady=0,width = 25,command = lambda:show_trip_info(trip_id))
    #here the command is going to call show_trip_info then pass the specific trip as parameter
    #then show_trip_info is going to loop though all the attributes of set trip
    btn.pack()


def show_trip_info(trip_id):
    clear_window()

    trip = available_trips[trip_id]

    for attribute, value in vars(trip).items():#vars trip retruns a dictionary
        #for example self.trip_id = trip_id becomes {trip_id:value}
        Label(win, text=f"{attribute}: {value}").pack()#creates a label for each attribute

    Button(win, text="Back", command=show_trips).pack()#calls show_trip

def show_trips():
    clear_window()#calls clear_windows to clear

    label = Label(
        win,
        text="Select a trip to view seats and make a reservation.",
        bg="lightgrey",
        fg="black",
        font=("Calibri", 22, "bold"),
        pady=25
    )
    label.pack(side="top", anchor="center")

    for i in available_trips:#loops through dictionary keys
        button(i)#creates a button for each key


show_trips()


label = Label(win, text="Select a trip to view seats and make a reservation.", bg="lightgrey", fg="black",
      font=("Calibri", 22, "bold"),pady=25)
label.pack(side="top",anchor = "center")



#for i  in available_trips:
    #button(i)
    #action(i)
win.mainloop()
