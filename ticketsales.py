#assume buying tickets from specific movie? or do we choose movie before tickets
print("Purchase tickets for [movie]")
print("Choose ticket type:\n 1-Child\n2-Adult\n3-Senior\n4-Student")
ticketType = input();
print(f"Enter number of {ticketType} tickets:")
ticketNum = input();
print(f"Currently in cart: \n{ticketNum} {ticketType} tickets")