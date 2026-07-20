import random
import time



#LISTS AND DICTIONARIES
seat_prefix = ['A', 'B', 'C', 'D', 'E', 'F']
seat_suffix = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10']
seat_selected = []

all_seats = {
}

snacks_items = {
    "1": ["Salted Popcorn", "250"],
    "2": ["Caramel Popcorn", "300"],
    "3": ["Pepsi", "100"],
    "4": ["Coca Cola", "100"],
    "5": ["Shawarma", "150"],
    "6": ["Frankie", "100"],
    "7": ["French Fries", "75"],
    "8": ["Water", "100"]
}



#SEAT MAKING
for i in seat_prefix:
    for j in seat_suffix:
        all_seats.update({i+j : "Available"})



#RANDOM BOOKED SEATS
booked_seat = random.randint(10, 15)
booked = random.sample(list(all_seats.keys()), booked_seat)
for seat in booked:
    all_seats.update({seat : "Booked"})



#DISPLAY SEATS (BOOKED AND AVAILABLE)
def seat_view():
    print()
    print()
    print("(EXIT)||     |          SCREEN         |      ||(EXIT)")
    print("______________________________________________________")
    print()
    print()

    for seat in all_seats:
        if all_seats[seat] != "Available":
            print("XXX", end="  ")
            if seat.endswith("10"):
                print()
            if seat.endswith("03") or seat.endswith("07"):
                print("   ", end="")

        else:
            print(seat, end="  ")
            if seat.endswith("10"):
                print()
            if seat.endswith("03") or seat.endswith("07"):
                print("   ", end="")




#COUNT TOTAL AVAILABLE SEATS
def seat_count():
    count = 0
    for seat in all_seats:
        if all_seats[seat] == "Available":
            count += 1
    return count



#SEAT BILLING
def seat_total():
    total = 0
    for selected_seat in seat_selected:
        if selected_seat.startswith("A") or selected_seat.startswith("B"):
            total = total + 150
        elif selected_seat.startswith("C") or selected_seat.startswith("D") or selected_seat.startswith("E"):
            total = total + 250
        else:
            total = total + 300
    return total



#SNACKS
def snacks(snacks_choice):
    total = 0
    if snacks_choice == "Y":
        print("----------- SNACKS -----------")
        for key, value in snacks_items.items():
            print(f"{key}. {value[0]:20} - ₹{value[1]:}")

        print()
        snack_number = input("Type the number/s corresponding to the snack/s you want to buy : ").strip().split()
        for a in range(len(snack_number)):
            while snack_number[a] not in snacks_items.keys():
                print(f"Snack number {snack_number[a]} listed is not available.")
                snack_number = input("Type the number/s corresponding to the snack/s you want to buy : ").strip().split()
            total += int(snacks_items.get(snack_number[a])[1])
    return total




#MAIN LOOP
def main():
    seat_view()
    print()
    print()
    seat_number = int(input("How many seats would you like to book? : "))

    #SEATS SHOULD BE LESS THAN OR EQUAL TO NO. OF AVAILABLE SEATS
    while seat_number <= 0 or seat_number > seat_count():
        print("Number of seats listed is invalid.")
        seat_number = int(input("How many seats would you like to book? : "))

    #SEATS TO BE BOOKED
    seat_selection = input("Enter the seat/s you would like to book : ").upper().strip().split()

    while len(seat_selection) != seat_number:
        print("Number of seats selected is invalid.")
        seat_selection = input("Enter the seat/s you would like to book : ").upper().strip().split()


    #SEAT BOOKING (ONLY AVAILABLE ONES)
    for x in range(len(seat_selection)):
            while all_seats.get(seat_selection[x]) != "Available":
                if seat_selection[x] not in all_seats:
                    print(f"{seat_selection[x]} is not a valid seat.")
                else:
                    print(f"Seat {seat_selection[x]} is not available.")
                replacement = input(f"Enter the replacement seat/s you would like to book for {seat_selection[x]}: ").upper().strip().split()
                seat_selection[x] = replacement[0]
            seat_selected.append(seat_selection[x])

            all_seats.update({seat_selection[x]:"Booked"})

    print()
    print("Booking successful")

    seat_view()
    print()
    print()
    time.sleep(2)
    snacks_choice = input("Would you like snacks (Y/N) : ").upper().strip()
    while snacks_choice != "Y" and snacks_choice != "N":
        print(f"{snacks_choice} is an invalid choice.")
        snacks_choice = input("Would you like snacks (Y/N) : ").upper().strip()
    if snacks_choice == "Y":
        snacks_total = snacks(snacks_choice)
        print(f"Your total is : ₹{snacks_total}")
    elif snacks_choice == "N":
        snacks_total = 0
        pass
    time.sleep(2)

    #BILLING
    sub_total = seat_total() + snacks_total
    tax = sub_total * 0.18
    grand_total = sub_total + tax
    print("---------------- BILL ----------------")
    print(f"Number of seats booked : {seat_number}")
    print(f"Total cost for booking : ₹{seat_total()}")
    print(f"Your snacks total : ₹{snacks_total}")
    print(f"TOTAL : ₹{sub_total}")
    print(f"Tax (18%) : {tax : .2f}")
    print(f"GRAND TOTAL : ₹{grand_total : .2f}")

main()