import sqlite3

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
        print(f"{title}:")
        for row in cur.fetchall():
            print(row)
    return
def viewTable(dbPath):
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
def viewMyTickets(dbPath):
    username = input("Enter your username: ").strip()
    con = sqlite3.connect(dbPath)
    cur = con.cursor()
    cur.execute("SELECT userID FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    if row is None:
        print(f"User {username} not found.")
        return
    user_id = row[0]
    cur.execute("""
        SELECT tickets.ticketID, movies.title, showings.time, ticketypes.typeName, tickets.quantity, tickets.cost
        FROM tickets
        JOIN showings ON tickets.showingID = showings.showingID
        JOIN movies ON showings.movieID = movies.movieID
        JOIN ticketypes ON tickets.typeID = ticketypes.typeID
        WHERE tickets.userID = ?
    """, (user_id,))
    tickets = cur.fetchall()
    if not tickets:
        print(f"No tickets found for user {username}.")
    else:
        print(f"Tickets for user {username}:")
        for ticket in tickets:
            print(ticket)
    return
viewTable("theaterMgmt.db")