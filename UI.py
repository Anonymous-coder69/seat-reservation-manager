
from tkinter import *
from tkinter import ttk
from trips_available import available_trips
from trip import Trip
from reservation_system import ReservationManager   # use your real file names
from storage import save_data, load_data
win = Tk()

manager = ReservationManager()
for trip in available_trips.values():
    manager.add_trip(trip, 10)      # placeholder fare, put your real ones here

load_data(manager)   # does nothing on first run; later it fills manager.trips with the saved seats
win.geometry("1200x500")
win.title("Transport Seat Reservation Manager")
win.config(bg="lightgrey")


def clear_window():
    for widget in win.winfo_children():#loops through widgets
        widget.destroy()#destroys them





def button(trip_id):
    t = manager.trips[trip_id]
    btn = Button(win, text=f"{trip_id}:{t.origin}→{t.destination}",
                 background="grey",
                 foreground="black", font=("Arial", 30, "bold"),
                 relief="raised", bd=8, activebackground="lightgrey",
                 activeforeground="blue", padx=0, pady=0, width=25,
                 command=lambda: show_trip_info(trip_id))
    btn.pack()
    #command = lamda is how each button gets a specific trip scope
    #here the command is going to call show_trip_info then pass the specific trip as parameter
    #then show_trip_info is going to loop though all the attributes of set trip and display each as a label


def entry(trip, seat, seat_buttons):
   entry_frame = Frame(win, bg="grey", bd=10,relief = "groove")
   entry_frame.place(x=500, y=100, width=200, height=130)
   Label(entry_frame,text="Enter ID:",bg = "grey").pack()
   user = Entry(entry_frame,relief = "groove")
   user.pack()

   error_label = Label(entry_frame, bg="grey", fg="red")
   error_label.pack()

   Button(entry_frame,text="Sumbit",width = 12,relief = "groove",
          command = lambda:submit(entry_frame, user, trip, seat, seat_buttons, error_label)
          ).pack(side = "right",anchor = "nw")

   
   Button(entry_frame,text="Cancel",width = 12,relief ="groove",
          command = lambda:cancel(entry_frame)).pack(side = "left",anchor = "ne")



def cancel(frame):
   frame.destroy()


def submit(frame, entry, trip, seat, seat_buttons, error_label):
    try:
        user_id = int(entry.get())
    except ValueError:
        error_label.config(text="Must be an integer.")
        return

    if manager.reserve_seat(trip.id, seat, user_id):
        seat_buttons[seat].config(text=f"{seat}: Reserved", bg="red")
        save_data(manager)
        frame.destroy()
    elif user_id in manager.reservations:
        error_label.config(text="ID already used.")
    else:
        error_label.config(text="Seat is already reserved.")

def show_trip_info(trip_id):
    clear_window()
    trip = manager.trips[trip_id]

    #trip = available_trips[trip_id]#retreives an existing object
    Lx = 800
    Ly = 40
    seat_buttons = {}

    for attribute, value in vars(trip).items():#vars trip retruns a dictionary
        #for example self.trip_id = trip_id becomes {trip_id:value}
        if attribute == "seats":#vars(trip) = {seats:{seat:status}}
            x = 20
            y= 20  
            for seat_number, seat_value in value.items():#loop through seat,status for each seat

             if seat_value is None:
              status = "Available"
              color = "green"
             else:
              status = "Reserved"
              color = "red"


             btn = Button(
                win,
                text=f"{seat_number}: {status}",bg=color
             ,command = lambda s=seat_number: entry(trip, s, seat_buttons)
             )
             btn.place(x=x,y=y)#create a button for each seat with its current status
             seat_buttons[seat_number] = btn#store each button in a dictionary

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
    Button(win,text="Cancel a reservation",command = lambda  :cancel_a_reservation(trip,seat_buttons)
                        #command = lambda:cancel_a_reservation(frame=entry_frame,entry, trip, seat, seat_buttons, error_label)
                        # trip, seat, seat_buttons, error_label
                        ).place(x=800,y=360)
    Button(win,text="Group reservation",command = lambda:group_reservation(trip,seat_buttons)
                            ).place(x=800,y=400)
    Button(win,text="Cancel Group reservation",command = lambda:cancel_group_reservation(trip,seat_buttons)
                                ).place(x=920,y=360)


def cancel_a_reservation(trip,seat_buttons):
    #frame, entry, trip, seat, seat_buttons, error_label
    entry_frame = Frame(win, bg="grey", bd=10,relief = "groove")
    entry_frame.place(x=500, y=100, width=200, height=130)
    Label(entry_frame,text="Enter ID:",bg = "grey").pack()
    user = Entry(entry_frame,relief = "groove")
    user.pack()
    error_label = Label(entry_frame, bg="grey", fg="red")
    error_label.pack()
    Button(entry_frame,text="Sumbit",width = 12,relief = "groove",
              command = lambda:submit_cancel(entry_frame, user, trip, seat_buttons,
                                       error_label)
              ).pack(side = "right",anchor = "nw")
    
       
    Button(entry_frame,text="Cancel",width = 12,relief ="groove",
              command = lambda:cancel(entry_frame)).pack(side = "left",anchor = "ne")
    
def submit_cancel(frame, entry, trip, seat_buttons, error_label):

    try:
        user_id = int(entry.get())

    except ValueError:
        error_label.config(text="Must be an integer.")
        return
    res = manager.reservations.get(user_id)
    if res is None or res["trip_id"] != trip.id:
        error_label.config(text="No reservation found.")
        return

    for seat in manager.cancel_reservation(user_id):
        seat_buttons[seat].config(text=f"{seat}: Available", bg="green")
    save_data(manager)
    frame.destroy()
'''
    released = trip.release_seats(user_id)

    if released:

        for seat in released:
            seat_buttons[seat].config(
                text=f"{seat}: Available",
                bg="green",
                state="normal"
            )

        frame.destroy()

    else:
        error_label.config(text="No reservation found.")
'''
def group_reservation(trip,seat_buttons):
       entry_frame = Frame(win, bg="grey", bd=10,relief = "groove")
       entry_frame.place(x=500, y=100, width=200, height=130)
       Label(entry_frame,text="Enter IDs sperated by spaces:\n(ex 101 102 103)",bg = "grey").pack()
       user = Entry(entry_frame,relief = "groove")
       user.pack()
       error_label = Label(entry_frame, bg="grey", fg="red")
       error_label.pack()
       Button(entry_frame,text="Sumbit",width = 12,relief = "groove",
                 command = lambda:submit_group_reservation(entry_frame,user,trip,error_label,seat_buttons)
                 ).pack(side = "right",anchor = "nw")
       
          
       Button(entry_frame,text="Cancel",width = 12,relief ="groove",
                 command = lambda:cancel(entry_frame)).pack(side = "left",anchor = "ne")
def submit_group_reservation(frame,entry,trip,error_label,seat_buttons):
     passengers_ids = entry.get().split()
     try:
         #trip.find_block(len(passengers_ids),passengers_ids)
         for i in passengers_ids:
             int(i)
     except ValueError:
         error_label.config(text="Must be consecutive integers.")
         return
     group = manager.reserve_group(trip.id, passengers_ids)
     if group:
        for seat in group:
            seat_buttons[seat].config(text=f"{seat}: Reserved", bg="red")
        save_data(manager)
        frame.destroy()
     else:
        error_label.config(text="No free block, or an ID is already used.")
     '''
     group = trip.find_block(len(passengers_ids),passengers_ids)
     if group:
         for seat in group:
             seat_buttons[seat].config(
                             text=f"{seat}: Reserved",
                             bg="red",
                             state="normal"
                         )
             
         frame.destroy()
     else:
          error_label.config(text="No group reservations available.")
             '''

def cancel_group_reservation(trip,seat_buttons):
              entry_frame = Frame(win, bg="grey", bd=10,relief = "groove")
              entry_frame.place(x=500, y=100, width=200, height=130)
              Label(entry_frame,text="Enter IDs sperated by spaces:\n(ex 101 102 103)",bg = "grey").pack()
              user = Entry(entry_frame,relief = "groove")
              user.pack()
              error_label = Label(entry_frame, bg="grey", fg="red")
              error_label.pack()
              Button(entry_frame,text="Sumbit",width = 12,relief = "groove",
                        command = lambda:submit_cancel_group(entry_frame,user,trip,error_label,seat_buttons)
                        ).pack(side = "right",anchor = "nw")
              Button(entry_frame,text="Cancel",width = 12,relief ="groove",
                               command = lambda:cancel(entry_frame)).pack(side = "left",anchor = "ne")
              
def submit_cancel_group(frame,entry,trip,error_label,seat_buttons):
     passengers_ids = entry.get().split() 
     try:
      for i in passengers_ids:
          int(i)
     except ValueError:
              error_label.config(text="Must be consecutive integers.")
              return
     released = []
     for i in passengers_ids:
        res = manager.reservations.get(int(i))
        if res and res["trip_id"] == trip.id:
            released += manager.cancel_reservation(i)

     if released:
        for seat in released:
            seat_buttons[seat].config(text=f"{seat}: Available", bg="green")
        save_data(manager)
        frame.destroy()
     else:
        error_label.config(text="No reservation found.")
     '''
     for i in passengers_ids:
            released = trip.release_seats(i)
            
            if released:
            
                    for seat in released:
                        seat_buttons[seat].config(
                            text=f"{seat}: Available",
                            bg="green",
                            state="normal"
                        )
            
                    frame.destroy()
            
            else:
                    error_label.config(text="No reservation found.")
'''
    
    
   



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

    for i in manager.trips:#loops through dictionary keys
        button(i)#creates a button for each key


show_trips()






win.mainloop()