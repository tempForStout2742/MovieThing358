import sqlite3
from movieManager import *
from showtime import *
from buyTicket import *
from ticketprice import *
from viewData import *
from addUser import *

dbPath = "theaterMgmt.db"
def openMainMenu(dbpath):
    print("Choose a function:")
    print("1. Buy Ticket")
    print("2. View My Tickets")
    print("3. Admin Interface")
    print("4. Exit")
    choice = input("Select an option: ").strip()

    if choice == "1":
        buytickets(dbpath)
        openMainMenu(dbpath)
    elif choice == "2":
        viewMyTickets(dbpath)
        openMainMenu(dbpath)
    elif choice == "3":
        tries = 0
        auth = False

        while tries < 3:
            username = input("Username: ").strip()
            password = input("Password: ").strip()

            with sqlite3.connect(dbpath) as connection:
                user = connection.execute(
                    "SELECT isAdmin FROM users WHERE username = ? AND password = ?",
                    (username, password)
                ).fetchone()

            if user is not None and user[0] == 1:
                auth = True
                break

            tries += 1
            if tries < 3:
                print(f"Invalid credentials or user is not admin. {3-tries} attempts remaining")

        if not auth:
            print("Too many unsuccessful attempts. Exiting program.")
            quit()

        print("Admin options:")
        print("1. Add movie")
        print("2. Add showtimes")
        print("3. Manage ticket types")
        print("4. View raw database data")
        print("5. Add admin user")
        print("6. Back to top menu")
        choice = input("Select an option: ").strip()
        if choice == "1":
            addMovie(dbpath)
            openMainMenu(dbpath)
        elif choice == "2":
            addShowtime(dbpath)
            openMainMenu(dbpath)
        elif choice == "3":
            setTicketPrices(dbpath)
            openMainMenu(dbpath)
        elif choice == "4":
            choice = input('Choose which to view:\n1. View data from one table\n2. View all table data\n')
            if choice == '1':
                viewTable(dbpath)
            elif choice == '2':
                viewAll(dbpath)
            openMainMenu(dbpath)
        elif choice == "5":
            print('Function not added yet')
            openMainMenu(dbpath)
        elif choice == "6":
            openMainMenu(dbpath)
        else:
            print("Invalid option.")
            openMainMenu(dbpath)
    elif choice == "4":
        print("Exiting program")
        quit()
    else:
        print("Invalid option.")
        openMainMenu(dbpath)

openMainMenu(dbPath)