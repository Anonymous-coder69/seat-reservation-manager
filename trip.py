seats = {"seat1":None,"seat2":23123,"seat3":None,"seat4":None,"seat5":None,"seat6":None,"seat7":67}
class Trip:
    def __init__(self,id,number,origin,destination,date,capacity):
        self.id = id 
        self.number = number
        self.origin = origin 
        self.destination = destination 
        self.date = date 
        self.capacity = capacity
        self.seats = {f"seat{i}":None for i in range(1,capacity+1)}
    def is_seat_free(self,seat):
        if seats[seat] is None:
            return seat 
        else:
            return False 
    def reserve_seat(self,seat,id):
        if self.is_seat_free(seat) == False:
            print("Seat taken.")
            return False 
        else:
            seats[seat] = id
            print(seats)
    def find_block(self,number_of_persons):
        counter = 0
        available = []
        ids = []
        for i in seats:
            if seats[i] is None:
                counter+=1
                available.append(i)
                if counter == number_of_persons:
                    count = 0
                    #break 
                    for i in range (1,number_of_persons+1):
                        id = int(input("Enter id:"))
                        ids.append(id)
                    for i in available:
                        seats[i] = ids[count]
                        count+=1
                    break


            else:
                counter = 0 
                available = []
        else:
            return False
        print(seats)
        
        
user = Trip(1234,8,3,3,3,3)
print(user.find_block(user.number))
#user = Trip("2345",2,3,4,6)
#user.reserve_seat("seat2",user.id)

