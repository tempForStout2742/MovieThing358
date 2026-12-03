import sqlite3
def addShowtime():
    conn = sqlite3.connect("movieTest.db")
    cursor = conn.cursor()

    count = int(input("How many showtimes are you adding? "))

    for i in range(count):
        movieId = int(input("Enter the movie ID: "))
        screenNum = int(input("Enter the screen number: "))
        showTime = input("Enter the showtime: ")
        ticketsLeft = int(input("Enter the number of tickets available: "))

        cursor.execute(
             """
            INSERT INTO showings (movieID, screenID, ticketsleft, showTime)
            VALUES (?, ?, ?, ?)
             """,
             (movieId, screenNum, ticketsLeft, showTime)
        )
        print(f"Added {showTime} Showtime for movie ID {movieId} on screen {screenNum}.")

    conn.commit()

    conn.close()

addShowtime()

def showShowtimes():
    conn = sqlite3.connect("movieTest.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT showingID, movieID, screenID, ticketsleft, showTime
        FROM showings
    """)

    for row in cursor.fetchall():
        print(row)
    conn.close()
showShowtimes()

