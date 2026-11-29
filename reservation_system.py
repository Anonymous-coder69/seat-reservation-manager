class ReservationManager:
    def __init__(self):
        self.trips = {}          #trip.id -> Trip
        self.fares = {}          #trip.id -> current fare
        self.reservations = {}   #ID typed by the user -> {"trip_id", "seats", "fare"}

    def add_trip(self, trip, fare):
        if trip.id in self.trips:
            return False
        self.trips[trip.id] = trip
        self.fares[trip.id] = fare
        return True

    def set_fare(self, trip_id, fare):
        #changes the price for FUTURE bookings only
        if trip_id not in self.trips:
            return False
        self.fares[trip_id] = fare
        return True

    #single seat: same inputs as the GUI (seat name + the ID the user typed)
    def reserve_seat(self, trip_id, seat, res_id):
        trip = self.trips.get(trip_id)
        if trip is None:
            return False
        try:
            res_id = int(res_id)
        except (TypeError, ValueError):
            return False
        if res_id in self.reservations:     #reservation IDs must be unique
            return False
        if seat not in trip.seats:          #seat must exist (is_seat_free would crash)
            return False
        if not trip.reserve_seat(seat, res_id):   #Trip checks that the seat is free
            return False
        self.reservations[res_id] = {"trip_id": trip_id, "seats": [seat],
                                     "fare": self.fares[trip_id]}
        return True

    #group: the list of IDs the user typed, one per person
    def reserve_group(self, trip_id, ids):
        trip = self.trips.get(trip_id)
        if trip is None:
            return False
        try:
            ids = [int(i) for i in ids]     #the GUI gives strings, Trip needs ints
        except (TypeError, ValueError):
            return False
        if not ids or len(set(ids)) != len(ids):
            return False                    #empty list or repeated ID
        if any(i in self.reservations for i in ids):
            return False                    #an ID is already used
        block = trip.find_block(len(ids), ids)   #first block of consecutive free seats
        if not block:
            return False                    #no block big enough -> reject
        for seat, i in zip(block, ids):
            self.reservations[i] = {"trip_id": trip_id, "seats": [seat],
                                    "fare": self.fares[trip_id]}
        return block

    #cancel: returns the list of released seats (empty list = nothing found)
    def cancel_reservation(self, res_id):
        try:
            res_id = int(res_id)
        except (TypeError, ValueError):
            return []
        res = self.reservations.pop(res_id, None)
        if res is None:
            return []
        return self.trips[res["trip_id"]].release_seats(res_id)

    def cancel_group(self, ids):
        released = []
        for i in ids:
            released += self.cancel_reservation(i)
        return released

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


