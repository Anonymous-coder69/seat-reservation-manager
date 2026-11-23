
from tkinter import *
from tkinter import ttk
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
    #command = lamda is how each button gets a specific trip scope
    #here the command is going to call show_trip_info then pass the specific trip as parameter
    #then show_trip_info is going to loop though all the attributes of set trip and display each as a label
    btn.pack()


def entry():
   entry_frame = Frame(win, bg="grey", bd=10,relief = "groove")
   entry_frame.place(x=500, y=100, width=200, height=130)
   Label(entry_frame,text="Enter ID:",bg = "grey").pack()
   user = Entry(entry_frame,relief = "groove")
   user.pack()


   Button(entry_frame,text="Sumbit",width = 12,relief = "groove",
          command = lambda:submit(entry_frame,user)).pack(side = "right",anchor = "nw")

   
   Button(entry_frame,text="Cancel",width = 12,relief ="groove",
          command = lambda:cancel(entry_frame)).pack(side = "left",anchor = "ne")



def cancel(frame):
   frame.destroy()


def submit(frame,entry):
   try:
      int(entry.get())
      frame.destroy()
      return True
   except:
      Label(frame,text = "Must be an interger.",bg="grey",fg="red",width = 20,
            font = ("Aririal",10,"bold")).place(x=10,y=80)
   



def show_trip_info(trip_id):
    clear_window()

    trip = available_trips[trip_id]#retreives an existing object
    Lx = 800
    Ly = 40
    seat_buttons = {}

    for attribute, value in vars(trip).items():#vars trip retruns a dictionary
        #for example self.trip_id = trip_id becomes {trip_id:value}
        if attribute == "seats":#vars(trip) = {seats:{seat:status}}
            x = 20
            y= 20  
            for seat_number, seat_value in value.items():#loop through seat,status for each seat
             seat_buttons[seat_number] = seat_value
             btn = Button(
                win,
                text=f"{seat_number}: {seat_value}"
             ,command = entry
             )
             btn.place(x=x,y=y)#create a button for each seat with its current status

             y+=30
             if y>400:
                x += 160
                y = 20

            #we have vars(trip) = {seats:{seat{i}:{status} for i in range 1 capacity + 1}}
            
        else:
         Label(win, text=f"{attribute}: {value}",
               bg="lightblue",
               fg="black",
               width = 25,
               relief = "solid",
               font=("Calibri", 22, "bold")).place(x=Lx,y=Ly)#creates a label for each attribute
         Ly+=40

    Button(win, text="Back", command=show_trips,width = 15).place(x=1070,y=15)#calls show_trip
    ttk.Separator(win, orient="vertical").place(x=800, y=0, height=2230)
    ttk.Separator(win,orient = "horizontal").place(x=800, y=350, width=2230)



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






win.mainloop()
