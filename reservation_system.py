class Trip:
    def __init__(self, id, number, origin, destination, date, capacity):
        self.id = id
        self.number = number
        self.origin = origin
        self.destination = destination
        self.date = date
        self.capacity = capacity
        self.seats = {f"seat{i}": None for i in range(1, capacity + 1)}

    # CHANGED: returns True/False and no longer crashes on a seat that doesn't exist
    def is_seat_free(self, seat):
        return seat in self.seats and self.seats[seat] is None

    def reserve_seat(self, seat, id):
        if self.is_seat_free(seat) == False:
            return False
        else:
            try:
                self.seats[seat] = int(id)
                return True
            except:
                return False

    # CHANGED: takes res_id (no input()), one ID for the whole group
    def find_block(self, number_of_persons, res_id):
        counter = 0
        available = []
        for s in self.seats:
            if self.seats[s] is None:
                counter += 1
                available.append(s)
                if counter == number_of_persons:
                    for x in available:
                        self.seats[x] = res_id
                    return available
            else:
                counter = 0
                available = []
        return False

    def release_seats(self, id):
        released = []
        for i in self.seats:
            if self.seats[i] == id:
                released.append(i)
                self.seats[i] = None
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
                count += 1
        return (count / self.capacity) * 100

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


class ReservationManager:
    def __init__(self):
        self.trips = {}          # trip.id -> Trip
        self.fares = {}          # trip.id -> current fare
        self.reservations = {}   # res_id -> {"trip_id", "seats", "fare"}
        self.next_id = 1

    def add_trip(self, trip, fare):
        if trip.id in self.trips:
            return False
        self.trips[trip.id] = trip
        self.fares[trip.id] = fare
        return True

    def set_fare(self, trip_id, fare):
        # changes the price for FUTURE bookings only
        if trip_id not in self.trips:
            return False
        self.fares[trip_id] = fare
        return True

    def reserve_seat(self, trip_id, seat_no):
        trip = self.trips.get(trip_id)
        if trip is None:
            return None
        seat = f"seat{seat_no}"
        res_id = self.next_id
        if trip.reserve_seat(seat, res_id):
            self.reservations[res_id] = {"trip_id": trip_id, "seats": [seat],
                                         "fare": self.fares[trip_id]}
            self.next_id += 1
            return res_id
        return None

    def reserve_group(self, trip_id, group_size):
        trip = self.trips.get(trip_id)
        if trip is None or group_size < 1:
            return None
        res_id = self.next_id
        block = trip.find_block(group_size, res_id)
        if block:
            self.reservations[res_id] = {"trip_id": trip_id, "seats": block,
                                         "fare": self.fares[trip_id]}
            self.next_id += 1
            return res_id
        return None

    def cancel_reservation(self, res_id):
        res = self.reservations.get(res_id)
        if res is None:
            return False
        self.trips[res["trip_id"]].release_seats(res_id)
        del self.reservations[res_id]
        return True

    def trip_report(self, trip_id):
        trip = self.trips.get(trip_id)
        if trip is None:
            return None
        total = sum(len(r["seats"]) * r["fare"]
                    for r in self.reservations.values() if r["trip_id"] == trip_id)
        return {
            "free_seats": trip.free_seats(),
            "percent_filled": trip.percentage_filled(),
            "longest_free_block": len(trip.longest_block()),
            "total_value": total,
        }


if __name__ == "__main__":
    rm = ReservationManager()
    t = Trip(1234, 8, "Beirut", "Tripoli", "2026-12-01", 10)
    rm.add_trip(t, 5.0)

    print(rm.reserve_seat(1234, 3))     # 1
    print(rm.reserve_seat(1234, 3))     # None (taken)
    print(rm.reserve_seat(1234, 99))    # None (doesn't exist)
    print(rm.reserve_group(1234, 4))    # 2 (seat4-seat7)
    print(rm.reserve_group(1234, 5))    # None (no block of 5)
    print(rm.trip_report(1234))

    rm.set_fare(1234, 8.0)              # old bookings keep fare 5.0
    print(rm.reserve_seat(1234, 1))     # 3, booked at 8.0
    print(rm.trip_report(1234))

    print(rm.cancel_reservation(2))     # True, frees seat4-seat7
    print(rm.trip_report(1234))
