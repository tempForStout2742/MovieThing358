import sqlite3
from movieManager import *
from showtime import *
from buyTicket import *
from ticketprice import *
from viewData import *
from addUser import *
from authGate import *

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
        print("Admin login required.")
        if adminCheck(dbpath) == True:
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
                addAdminUser(dbpath)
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