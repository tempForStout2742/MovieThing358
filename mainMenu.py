import sqlite3
from showtime import *
from buyTicket import *
from ticketprice import *
from viewData import *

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
        return
    elif choice == "2":
        viewAll(dbpath)
        return
    elif choice == "3":
        print("Admin options:")
        print("1. Add movie")
        print("2. Add showtimes")
        print("3. Manage ticket types")
        print("4. View raw database data")
        print("5. Add admin user")
        print("6. Back to top menu")
        choice = input("Select an option: ").strip()
        if choice == "1":
            print('Function not added yet')
            quit("Exiting")
        elif choice == "2":
            addShowtime(dbpath)
            con.commit()
            con.close()
            quit()
        elif choice == "3":
            print('Function will be added soon')
            quit("Exiting")
        elif choice == "4":
            choice = input('Choose which to view:\n1. View data from one table\n2. View all table data\n')
            if choice == '1':
                viewTable(dbpath)
            elif choice == '2':
                viewAll(dbpath)
            return
        elif choice == "5":
            print('Function not added yet')
            quit("Exiting")
        elif choice == "6":
            openMainMenu(dbpath)

    elif choice == "4":
        print("Exiting program")
        quit()
    else:
        print("Invalid option.")
    con.close()

openMainMenu(dbPath)