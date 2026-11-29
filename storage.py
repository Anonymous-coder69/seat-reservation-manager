import json
import os

from trip import Trip #loads the trip class from the reservation_system file


def save_data(manager, filename="reservations.json"):
    #turn the objects into plain dictionaries/lists that JSON understands
    data = {
       # "next_id": manager.next_id,
        "trips": [
            {
                "id": t.id,
                "number": t.number,
                "origin": t.origin,
                "destination": t.destination,
                "date": t.date,
                "capacity": t.capacity,
                "seats": t.seats,
                "fare": manager.fares[t.id],
            }
            for t in manager.trips.values()
        ],
        "reservations": manager.reservations,
    }
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)


def load_data(manager, filename="reservations.json"):
    if not os.path.exists(filename):
        return False                    #first run: nothing saved yet
    try:
        with open(filename, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        return False                    #file is broken

    manager.trips = {}
    manager.fares = {}
    for t in data["trips"]:
        trip = Trip(t["id"], t["number"], t["origin"],
                    t["destination"], t["date"], t["capacity"])
        trip.seats = t["seats"]         #restore which seats are taken
        manager.trips[trip.id] = trip
        manager.fares[trip.id] = t["fare"]

    #JSON turns the integer keys 1, 2, 3 into "1", "2", "3": convert back
    manager.reservations = {int(k): v for k, v in data["reservations"].items()}
    #manager.next_id = data["next_id"]
    return True