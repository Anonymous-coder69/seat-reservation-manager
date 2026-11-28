#seats = {"seat1":None,"seat2":23123,"seat3":None,"seat4":None,"seat5":None,"seat6":None,"seat7":67}
from reservation_system import reservationManager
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
        if self.seats[seat] is None:
            return seat 
        else:
            return False 
    def reserve_seat(self,seat,id):
        if self.is_seat_free(seat) == False:
            return False
        else:
            try:
             self.seats[seat] = int(id)
             return True
            except:
                return False
    def find_block(self,number_of_persons,ids):
        counter = 0
        available = []
        #ids = []
        for i in self.seats:
            if self.seats[i] is None:
                counter+=1
                available.append(i)
                if counter == number_of_persons:
                    count = 0
                    #for i in range (1,number_of_persons+1):
                        #id = int(input("Enter id:"))
                        #ids.append(id)
                    for i in available:
                        self.seats[i] = ids[count]
                        count+=1
                    break


            else:
                counter = 0 
                available = []
        else:
            return False
        return available
    def release_seats(self,id):
        released = []
        for i in self.seats:
            if self.seats[i] == id:
                released.append(i)
                self.seats[i] = None 
                #return True
        return released 
    def free_seats(self):
        free = []
        for i in self.seats:
            if self.seats[i] is None:
                free.append(i)
        return free 
    def percentage_filled(self):
        count = 0
        for i in self.seats:
            if self.seats[i] is not None:
                count+=1 
        return (count/self.capacity)*100
    def longest_block(self):
        best = []
        current = []
        for seat in self.seats:            
            if self.seats[seat] is None:
                current.append(seat)
                if len(current) > len(best):
                    best = current[:] 
            else:  
                current = []            
        return best

        
#user = Trip(1234,8,3,3,3,3)
#print(user.find_block(user.number))
#user = Trip("2345",2,3,4,6)
#user.reserve_seat("seat2",user.id)

