# Movie Theatre Ticket Booking Simulator

A Python command-line program that simulates a simple movie theatre booking experience. Users can view a seating layout, choose available seats, add snacks, and receive an itemised bill.

## Features

- Generates a 60-seat layout across rows A–F, with 10 seats per row
- Randomly marks 10–15 seats as already booked at the start of each run
- Displays available and booked seats in a theatre-style layout
- Accepts multiple seat selections and checks availability
- Calculates ticket prices based on the selected row
- Offers a snack menu with individual item prices
- Calculates the subtotal, 18% tax, and final bill

## Ticket Pricing

Ticket prices depend on the row:

| Rows | Price per seat |
| --- | ---: |
| A–B | ₹150 |
| C–E | ₹250 |
| F | ₹300 |

## Snack Menu

| Item | Price |
| --- | ---: |
| Salted Popcorn | ₹250 |
| Caramel Popcorn | ₹300 |
| Pepsi | ₹100 |
| Coca Cola | ₹100 |
| Shawarma | ₹150 |
| Frankie | ₹100 |
| French Fries | ₹75 |
| Water | ₹100 |

Snack selections are entered using the corresponding menu numbers. Enter a number more than once to add multiple servings of an item.

## Run Locally

**Requirement:** Python 3

1. Clone the repository:

   ```bash
   git clone https://github.com/Thota-Yatin-123/simple-cinema-ticket-booking-simulator.git
   cd simple-cinema-ticket-booking-simulator
   ```

2. Run the program:

   ```bash
   python3 SimplifiedCinemaTicketBookingSimulator.py
   ```

No external Python packages are required.

## How It Works

1. The program creates the seating layout and randomly assigns a set of seats as booked.
2. The user chooses how many seats to reserve and enters the desired seat numbers.
3. The program checks that each selected seat exists and is available. If a seat cannot be booked, the user is prompted for a replacement.
4. The user can choose whether to add snacks.
5. The program calculates the ticket and snack costs, adds 18% tax, and prints the final bill.

## Concepts Practised

- Functions and program decomposition
- Lists and dictionaries for storing seats and menu items
- Nested loops for generating and displaying the seating layout
- Random number generation for initial booked seats
- Input validation and conditional logic
- Aggregating prices and calculating tax
- Formatting console output

## Scope

This is a learning project that simulates a booking flow in a single run. Seat availability is held in memory and is reset each time the program starts; it does not use a database, process payments, or connect to a real cinema.

## Author

**Yatin Thota**
