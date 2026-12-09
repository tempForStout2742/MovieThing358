import sqlite3
from tkinter.font import names

def viewAll(dbPath):
    con = sqlite3.connect(dbPath)
    cur = con.cursor()
    tables = (
        ("movies", "Movies"),
        ("showings", "Showings"),
        ("tickets", "Tickets"),
        ("ticketypes", "Ticket Types"),
        ("users", "Users"),
        ("screens", "Screens"),
    )

    for table, title in tables:
        cur.execute(f"SELECT * FROM {table}")
        names = [description[0] for description in cur.description]
        print(f"{title}:")
        print(names)
        for row in cur.fetchall():
            print(row)
    return
def viewTable(dbPath):
    try:
        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        print('Choose table data to view:')
        print('1. Movies\n2. Screens\n3. Showings\n4. Users\n5. Tickets\n6. Ticket Types\n7. Back to top menu')
        choice=input()
        if choice=='1':
            table = "movies"
        elif choice=='2':
            table = "screens"
        elif choice=='3':
            table = "showings"
        elif choice=='4':
            table = "users"
        elif choice=='5':
            table = "tickets"
        elif choice=='6':
            table = "ticketypes"
        elif choice=='7':
            return
        else:
            print("Table not found")
            return
        cur.execute(f"SELECT * FROM {table}")
        names = [description[0] for description in cur.description]
        print(names)
        for row in cur.fetchall():
            print(row)
        return
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return
def viewMyTickets(dbPath):
    try:
        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        while True:
            username = input("Enter your username: ").strip()
            cur.execute("SELECT userID FROM users WHERE username = ?", (username,))
            row = cur.fetchone()
            if row is None:
                print(f"User {username} not found. Try again or type exit to quit.")
                if username.lower() == "exit":
                    return
            else:
                break
        user_id = row[0]
        cur.execute("""
            SELECT tickets.ticketID, movies.title, showings.time, ticketypes.typeName, tickets.quantity, tickets.cost, screens.name
            FROM tickets
            JOIN showings ON tickets.showingID = showings.showingID
            JOIN screens ON showings.screenID = screens.screenID
            JOIN movies ON showings.movieID = movies.movieID
            JOIN ticketypes ON tickets.typeID = ticketypes.typeID
            WHERE tickets.userID = ?
        """, (user_id,))
        tickets = cur.fetchall()
        print(f"Tickets for user {username}:")
        # print("Ticket ID | Movie Title | Showtime | Ticket Type | Quantity | Cost")
        for ticket in tickets:
            print(f"Order ID: {ticket[0]} | {ticket[4]} tickets for \"{ticket[1]}\" at {ticket[2]}, screen {ticket[6]} | Ticket Type: {ticket[3]} | Quantity: {ticket[4]} | Cost: ${ticket[5]:.2f}")
        return
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return