import sqlite3
path = "theaterMgmt.db"

def addShowtime(dbpath):
    try:
        conn = sqlite3.connect(dbpath)
        cursor = conn.cursor()

        count = int(input("How many showtimes are you adding? "))

        for i in range(count):
            cursor.execute("SELECT movieID, title FROM movies")
            movies = cursor.fetchall()
            print("Available movies")
            for option, (movie_id, title) in enumerate(movies, start=1):
                print(f"{option}. {title}")
            movieId = movies[int(input("Select a movie: ")) - 1][0]

            cursor.execute("SELECT screenID, name, seats FROM screens")
            screens = cursor.fetchall()
            print("Available screens")
            for option, (screen_id, name, seats) in enumerate(screens, start=1):
                print(f"{option}. {name} (capacity: {seats} seats)")
            selectedScreen = screens[int(input("Select a screen: ")) - 1]
            screenNum = selectedScreen[0]
            ticketsLeft = selectedScreen[2]

            showTime = input("Enter the showtime: ")

            cursor.execute(
                """
                INSERT INTO showings (movieID, screenID, ticketsleft, time)
                VALUES (?, ?, ?, ?)
                """,
                (movieId, screenNum, ticketsLeft, showTime)
            )
            print(f"Added {showTime} Showtime for movie ID {movieId} on screen {screenNum}.")

        conn.commit()
        conn.close()
        return
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return

# This function is no longer necessary because we now have the viewData function
# def showShowtimes(dbpath):
#     conn = sqlite3.connect(dbpath)
#     cursor = conn.cursor()
    
#     cursor.execute("""
#         SELECT showingID, movieID, screenID, ticketsleft, showTime
#         FROM showings
#     """)

#     for row in cursor.fetchall():
#         print(row)
#     conn.close()
#     return

