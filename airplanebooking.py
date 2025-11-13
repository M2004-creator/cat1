name = input("Enter passenger name: ")
destination = input("Enter destination: ")
flight_number = input("Enter flight number: ")
seat_class = input("Enter seat class (economy/business/first class): ").lower()
valid_classes = {"economy", "business", "first class"}
ticket_cost = 0
if seat_class not in valid_classes:
    print("Invalid seat class.")
else:
    if seat_class == "economy":
        ticket_cost = 8000
    elif seat_class == "business":
        ticket_cost = 15000
    elif seat_class == "first class":
        ticket_cost = 25000
    print("\n--- Flight Ticket ---")
    print(f"Passenger name: {name}")
    print(f"Flight number: {flight_number}")
    print(f"Destination: {destination}")
    print(f"Seat class: {seat_class.title()}")
    print(f"Ticket cost: (kes){ticket_cost}") 
