# Transport Seat Reservation Manager

A Python 3 application with a tkinter window for reserving and cancelling seats on transport trips. Built for CSC243/BIF243 (Fall 2026) by [FILL IN: Student A] and [FILL IN: Student B].

## Features

1. **Reserve a seat**: click a seat on a trip and enter an integer passenger ID.
2. **Cancel a reservation**: enter a passenger ID to free every seat held by that ID.
3. **Group reservation**: enter several passenger IDs separated by spaces. The program finds a block of consecutive free seats and gives one seat to each ID.
4. **Cancel group reservation**: enter the passenger IDs separated by spaces to free their seats.
5. **Save / Load**: [FILL IN: describe how reservations are saved to and loaded from a local file, and what happens when the file is missing].

## Project files

| File | Purpose |
|---|---|
| `UI.py` | The tkinter interface and the program's entry point |
| `trip.py` | The `Trip` class: seat data and the reservation logic |
| `trips_available.py` | Sample data: the `available_trips` dictionary of six `Trip` objects |
| `AI_USE.md` | Each student's statement of AI use |
| `README.md` | This file |

## How to run

1. Install Python 3. The tkinter library comes with standard Python installs. On some Linux systems it is a separate package (for example `sudo apt install python3-tk`).
2. Keep `UI.py`, `trip.py` and `trips_available.py` in the same folder.
3. Open a terminal in that folder and run:

```
python UI.py
```

On some systems the command is `python3 UI.py`.

## Menu choices

**Trip list screen.** The program opens with one button per trip, labelled with the trip ID and route, for example `T01:Beirut→Tripoli`. Click a button to open that trip.

**Trip screen.**

| Control | What it does |
|---|---|
| Seat button (green = Available, red = Reserved) | Opens a box asking for a passenger ID, then reserves that seat |
| Cancel a reservation | Asks for a passenger ID and frees all seats reserved under it |
| Group reservation | Asks for passenger IDs separated by spaces and reserves a block of consecutive seats |
| Cancel Group reservation | Asks for passenger IDs separated by spaces and frees their seats |
| Back | Returns to the trip list |
| Cancel (inside an input box) | Closes the box without changing anything |

The right side of the trip screen shows the trip's ID, number, origin, destination, date and capacity.

[FILL IN: add the Save and Load controls here once they are in the interface.]

## Input checks

| Message shown | When it appears |
|---|---|
| `Must be an integer.` | A passenger ID is not a whole number |
| `Seat is already reserved.` | The chosen seat is already taken |
| `No reservation found.` | No seat is reserved under the ID entered for cancellation |
| `Must be consecutive integers.` | An ID in a group entry is not a whole number |
| `No group reservations available.` | The trip has no block of consecutive free seats large enough for the group |

[FILL IN: confirm that a rejected action leaves all existing records unchanged.]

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

[FILL IN: describe the second class and its methods.]

## How to test

Run the program and test each feature by hand. For each one, try valid input, invalid input, an exact limit (for example the last free seat on a trip, or a group exactly as large as the longest free block), a case with no matching records (for example cancelling an ID that has no reservation), and, for Save/Load, a missing file.

Each test is recorded with its input, expected result, actual result and pass/fail in the test table: [FILL IN: link to the test table in the report or appendix].

## Who did what

| Student | Feature(s) | Functions / methods | Tests | GitHub issues and pull requests |
|---|---|---|---|---|
| [FILL IN: Student A] | [FILL IN] | [FILL IN] | [FILL IN] | [FILL IN: links] |
| [FILL IN: Student B] | [FILL IN] | [FILL IN] | [FILL IN] | [FILL IN: links] |

Shared work: [FILL IN: for example testing and combining the code].

## AI use

See `AI_USE.md` for each student's statement.
