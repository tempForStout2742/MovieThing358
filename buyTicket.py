import sqlite3
con = sqlite3.connect("<Filepath>")
cur = con.cursor()

def viewAll():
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

def buytickets():
    cur.execute("SELECT movieID, title FROM movies")
    movies = cur.fetchall()
    print("Available movies")
    for i, (movie_id, title) in enumerate(movies, start=1):
        print(f"{i}. {title}")
    movie_id = movies[int(input("Select a movie: ")) - 1][0]

    cur.execute("""
        SELECT showings.showingID, showings.time, screens.name, screens.seats
        FROM showings
        JOIN screens ON showings.screenID = screens.screenID
        WHERE showings.movieID = ?
    """, (movie_id,))
    showings = cur.fetchall()
    print("Showtimes")
    for i, (showing_id, time, screen_name, seats) in enumerate(showings, start=1):
        print(f"{i}. {time} - {screen_name} (capacity: {seats} seats)")
    showing_id = showings[int(input("Select a showtime: ")) - 1][0]

    quantity = int(input("How many tickets? "))

    cur.execute("SELECT typeID, typeName, price FROM ticketypes")
    ticket_types = cur.fetchall()
    print("Ticket types")
    for i, (type_id, type_name, price) in enumerate(ticket_types, start=1):
        print(f"{i}. {type_name} - ${price}")
    type_id = ticket_types[int(input("Select a ticket type: ")) - 1][0]

    username = input("Username: ").strip()
    cur.execute("SELECT userID FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    if row is None:
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, ""))
        user_id = cur.lastrowid
        print("User {username} not found, created new user with username {username}.")
    else:
        user_id = row[0]

    cur.execute(
        "INSERT INTO tickets (showingID, userID, typeID, quantity) VALUES (?, ?, ?, ?)",
        (showing_id, user_id, type_id, quantity),
    )
    con.commit()
    print("Tickets booked.")

print("Choose a function:")
print("1. Buy Ticket")
print("2. View All")
choice = input("Select an option: ").strip()

if choice == "1":
    buytickets()
    con.commit()
    con.close()
    quit()
elif choice == "2":
    viewAll()
    con.commit()
    con.close()
    quit()
else:
    print("Invalid option.")
con.close()
