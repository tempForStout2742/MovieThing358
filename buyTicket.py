
def buyTicket(movie, showtime, ticketQuantity,ticketPrice):
    if ticketQuantity <= 0:
        print("Invalid ticket quantity.")
        return False
    totalPrice = ticketPrice * ticketQuantity
    print("Ticket Purchase")
    print(f"Movie: {movie}")
    print(f"Showtime: {showtime}")
    print(f"Number of Tickets: {ticketQuantity}")
    print(f"Total Price: ${totalPrice}")

    confirmPurchase = input("Confirm purchase? (yes/no): ")
    if confirmPurchase.lower() == "yes":
        print("Purchase successful")
        return True
    else:
        print("Purchase cancelled")
        return False