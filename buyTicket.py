from importlib.resources import path
import sqlite3
from addUser import addNormalUser
from authGate import normalAuth
def buytickets(dbPath):
    try:
        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        cur.execute("SELECT movieID, title, runtime FROM movies")
        movies = cur.fetchall()
        print("Available movies")
        for i, (movie_id, title, runtime) in enumerate(movies, start=1):
            print(f"{i}. {title}\n   Runtime: {runtime} minutes")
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
        while True:
            try:
                selection = int(input("Select a showtime: "))
                if 1 <= selection <= len(showings):
                    break
                print(f"Enter a number between 1 and {len(showings)}.")
            except ValueError:
                print("Enter a valid integer.")
        selected_showing = showings[selection - 1]
        showing_id = selected_showing[0]
        seats = selected_showing[3]

        while True:
            try:
                quantity = int(input("How many tickets? "))
                if quantity >0 and quantity < seats:
                    break
                print(f"Enter a number of tickets between 1 and {seats - 1}.")
            except ValueError:
                print("Enter a valid integer.")

        cur.execute("SELECT typeID, typeName, price FROM ticketypes")
        ticket_types = cur.fetchall()
        print("Ticket types")
        for i, (type_id, type_name, price) in enumerate(ticket_types, start=1):
            print(f"{i}. {type_name} - ${price}")
        type_id = ticket_types[int(input("Select a ticket type: ")) - 1][0]

        hasAcc = input("Do you already have an account? (y/n): ").strip().lower()
        if hasAcc == 'y':
            uID = normalAuth(dbPath)
            print("Authenticated") #For debugging
        else:
            uID = addNormalUser(dbPath)
            print('Not authenticated') #For debugging
        if uID > -1:
            print(uID)
            cur.execute(
                "INSERT INTO tickets (showingID, userID, quantity, typeID) VALUES (?, ?, ?, ?)",
                (showing_id, uID, quantity, type_id)
            )
            print(f"Tickets booked successfully")
            con.commit()
        else:
            print("Login failed. No ticket booked")
    except:
        print(Exception)
        return
# def debug():
#     import sqlite3
#     con = sqlite3.connect('theaterMgmt.db')
#     cur = con.cursor()
#     print('doin')
#     cur.execute(
#                 "INSERT INTO tickets (showingID, userID, quantity, typeID) VALUES (?, ?, ?, ?)",
#                 (2, 2, 1, 2)
#     )
#     print('dun')
#debug()