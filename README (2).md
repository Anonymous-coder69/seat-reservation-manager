# Transport Seat Reservation Manager

A Python 3 application with a tkinter window for reserving and cancelling seats on transport trips. Built for CSC243/BIF243 (Fall 2026) by [FILL IN: Student A] and [FILL IN: Student B].

## Features

1. **Reserve a seat**: click a seat on a trip and enter an integer passenger ID.
2. **Cancel a reservation**: enter a passenger ID to free the seat held by that ID on the open trip.
3. **Group reservation**: enter several passenger IDs separated by spaces. The program finds a block of consecutive free seats and gives one seat to each ID.
4. **Cancel group reservation**: enter the passenger IDs separated by spaces to free their seats.
5. **Save / Load**: every successful change is saved automatically to `reservations.json`, and the file is loaded when the program starts (see [Save and load](#save-and-load)).

Each passenger ID can hold only one reservation at a time, across all trips.

## Project files

| File | Purpose |
|---|---|
| `UI.py` | The tkinter interface and the program's entry point |
| `trip.py` | The `Trip` class: seat data and the seat-level logic |
| `trips_available.py` | Sample data: the `available_trips` dictionary of six `Trip` objects |
| `reservation_system.py` | The `ReservationManager` class: reservation records, fares, rules for single and group bookings |
| `storage.py` | `save_data` and `load_data`: reading and writing `reservations.json` |
| `reservations.json` | Created by the program after the first successful change. Not part of the source code |
| `AI_USE.md` | Each student's statement of AI use |
| `README.md` | This file |

How the files connect: `UI.py` calls `ReservationManager`, which calls `Trip` to change seats. `UI.py` calls `storage.py` to save after each change and to load at start-up.

## How to run

1. Install Python 3. The tkinter library comes with standard Python installs. On some Linux systems it is a separate package (for example `sudo apt install python3-tk`).
2. Keep `UI.py`, `trip.py`, `trips_available.py`, `reservation_system.py` and `storage.py` in the same folder.
3. Open a terminal in that folder and run:

```
python UI.py
```

On some systems the command is `python3 UI.py`. Run the program from the project folder, because `reservations.json` is saved in the folder you run it from.

## Menu choices

**Trip list screen.** The program opens with one button per trip, labelled with the trip ID and route, for example `T01:Beirut→Tripoli`. Click a button to open that trip.

**Trip screen.**

| Control | What it does |
|---|---|
| Seat button (green = Available, red = Reserved) | Opens a box asking for a passenger ID, then reserves that seat |
| Cancel a reservation | Asks for a passenger ID and frees the seat reserved under it on this trip |
| Group reservation | Asks for passenger IDs separated by spaces and reserves a block of consecutive seats |
| Cancel Group reservation | Asks for passenger IDs separated by spaces and frees their seats |
| Back | Returns to the trip list |
| Cancel (inside an input box) | Closes the box without changing anything |

The right side of the trip screen shows the trip's ID, number, origin, destination, date and capacity.

There are no Save or Load buttons. Saving and loading happen automatically.

## Save and load

- **Saving.** After every successful reserve or cancel (single or group), `UI.py` calls `save_data`, which writes all trips, seats, fares and reservations to `reservations.json`.
- **Loading.** At start-up `UI.py` first builds the six sample trips, then calls `load_data`. If a saved file exists, its trips and reservations replace the sample data, so the seats appear as they were when the program closed.
- **Missing file.** On the first run there is no file. `load_data` returns `False`, the program starts with the six sample trips and all seats free, and the file is created at the first successful change.
- **Unreadable file.** If the file is not valid JSON, `load_data` also returns `False` and the program starts with the sample data. The broken file is overwritten at the next successful change.
- **File format.** `reservations.json` has two parts: `trips` (a list with each trip's id, number, origin, destination, date, capacity, seats and fare) and `reservations` (passenger ID → trip ID, seats and fare). JSON stores the passenger IDs as text, so `load_data` converts them back to integers.
- **Starting over.** Close the program and delete `reservations.json`.

## Input checks

| Message shown | When it appears |
|---|---|
| `Must be an integer.` | A passenger ID is not a whole number (reserve a seat, cancel a reservation) |
| `ID already used.` | The passenger ID already holds a reservation (on any trip) |
| `Seat is already reserved.` | The ID is new, but the chosen seat is already taken |
| `No reservation found.` | No seat is reserved on this trip under the ID entered. For a group cancel, none of the IDs has a reservation on this trip |
| `Must be consecutive integers.` | An ID in a group entry (reserve or cancel) is not a whole number |
| `No free block, or an ID is already used.` | The trip has no block of consecutive free seats large enough for the group, or an ID in the group is already used, repeated, or missing |

A rejected action leaves all existing records unchanged. `ReservationManager` checks the input before it changes any seat or reservation record, and the interface saves only after a successful action.

## Sample data

`trips_available.py` holds six sample trips:

| ID | Route | Date and time | Seats |
|---|---|---|---|
| T01 | Beirut → Tripoli | 2026-12-01 07:30 | 12 |
| T02 | Beirut → Sidon | 2026-12-01 09:00 | 20 |
| T03 | Jounieh → Byblos | 2026-12-02 08:00 | 6 |
| T04 | Beirut → Tyre | 2026-12-03 14:00 | 40 |
| T05 | Tripoli → Beirut | 2026-12-04 17:30 | 20 |
| T06 | Sidon → Jounieh | 2026-12-05 06:45 | 12 |

`UI.py` gives every sample trip the same placeholder fare of 10.

## Classes

**`Trip`** (in `trip.py`) stores `id`, `number`, `origin`, `destination`, `date`, `capacity` and `seats`. The `seats` dictionary maps names like `"seat1"` to `None` when the seat is free, or to the passenger ID when it is reserved.

| Method | What it does |
|---|---|
| `is_seat_free(seat)` | Checks whether a seat is free |
| `reserve_seat(seat, id)` | Reserves a free seat for a passenger ID |
| `find_block(number_of_persons, ids)` | Finds consecutive free seats for a group and assigns the IDs to them |
| `release_seats(id)` | Frees every seat held by a passenger ID and returns the seats freed |
| `free_seats()` | Lists all free seats |
| `percentage_filled()` | Calculates the percentage of seats reserved |
| `longest_block()` | Finds the longest run of consecutive free seats |

**`ReservationManager`** (in `reservation_system.py`) keeps three dictionaries: `trips` (trip ID → `Trip`), `fares` (trip ID → current fare) and `reservations` (passenger ID → `{"trip_id", "seats", "fare"}`). It adds the rules that apply across trips, such as unique passenger IDs, and records the fare each passenger paid at booking time.

| Method | What it does |
|---|---|
| `add_trip(trip, fare)` | Adds a trip with a starting fare. Returns `False` if the trip ID already exists |
| `set_fare(trip_id, fare)` | Changes the fare for future bookings only. Existing reservations keep the fare they were booked at |
| `reserve_seat(trip_id, seat, res_id)` | Reserves one seat. Rejects an unknown trip or seat, a non-integer ID, an ID already used, or a seat already taken |
| `reserve_group(trip_id, ids)` | Converts the IDs to integers, rejects an empty list or a repeated or used ID, then asks `Trip.find_block` for the first block of consecutive free seats. Returns the seats, or `False` |
| `cancel_reservation(res_id)` | Removes the reservation record and frees the seat. Returns the list of seats freed (empty if the ID is not found) |
| `cancel_group(ids)` | Cancels each ID and returns all the seats freed |
| `trip_report(trip_id)` | Returns a dictionary with the free seats, percentage filled, length of the longest free block and total value of the reservations on that trip |

**`storage.py`** has two functions rather than a class:

| Function | What it does |
|---|---|
| `save_data(manager, filename="reservations.json")` | Turns the trips, seats, fares and reservations into plain dictionaries and lists and writes them as JSON |
| `load_data(manager, filename="reservations.json")` | Reads the file, rebuilds each `Trip` with its saved seats, restores the fares and reservations, and returns `True`. Returns `False` if the file is missing or is not valid JSON |

## Known limitations

- Fares are stored and recorded in each reservation, but the interface does not show them yet, and all sample trips use the placeholder fare.
- `set_fare`, `trip_report` and `cancel_group` exist in `ReservationManager` but are not connected to a button. The interface runs its own loop for group cancellation.
- When cancelling a group, IDs without a reservation on the open trip are skipped, and the action succeeds if at least one ID is found.
- A saved `reservations.json` replaces the sample trips, so a change to `trips_available.py` shows only after the file is deleted.
- `load_data` handles a missing file and invalid JSON, but not a valid JSON file with missing fields.

## How to test

Run the program and test each feature by hand. For each one, try valid input, invalid input, an exact limit (for example the last free seat on a trip, or a group exactly as large as the longest free block), a case with no matching records (for example cancelling an ID that has no reservation), and, for Save/Load, a missing file and an unreadable file. To test loading, make a reservation, close the program, start it again and check the seat is still red.

Each test is recorded with its input, expected result, actual result and pass/fail in the test table: [FILL IN: link to the test table in the report or appendix].

## Who did what

| Student | Feature(s) | Functions / methods | Tests | GitHub issues and pull requests |
|---|---|---|---|---|
| [FILL IN: Student A] | Trip list and trip screens, seat buttons, single and group reserve and cancel dialogs, `Trip` class, sample trips | `UI.py` functions (`show_trips`, `button`, `show_trip_info`, `entry`, `submit`, `cancel_a_reservation`, `submit_cancel`, `group_reservation`, `submit_group_reservation`, `cancel_group_reservation`, `submit_cancel_group`, `clear_window`, `cancel`); `Trip` methods; `available_trips` | [FILL IN] | [FILL IN: links] |
| [FILL IN: Student B] | Reservation records and rules (unique IDs, fares, group validation), trip report, Save/Load | `ReservationManager` methods (`add_trip`, `set_fare`, `reserve_seat`, `reserve_group`, `cancel_reservation`, `cancel_group`, `trip_report`); `save_data`; `load_data` | [FILL IN] | [FILL IN: links] |

Shared work: [FILL IN: for example connecting the interface to `ReservationManager` and `storage.py`, testing and combining the code].

## AI use

See `AI_USE.md` for each student's statement.
