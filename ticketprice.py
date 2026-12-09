import sqlite3


def setTicketPrices(dbPath):
    try:
        """Menu to view, add, and edit rows in the ticketypes table."""
        connection = sqlite3.connect(dbPath)
        cur = connection.cursor()
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return
    def showTypes():
        try:
            cur.execute("SELECT typeID, typeName, price FROM ticketypes ORDER BY typeID;")
            rows = cur.fetchall()
            print("\n===== CURRENT TICKET TYPES =====")
            if not rows:
                print("No ticket types yet.")
            for typeID, typeName, price in rows:
                print(f"{typeID}. {typeName}: ${price}")
            return rows
        except:
            print('Something went wrong (likely invalid input). Restarting program.')
            return
    def askPrice(prompt):
        try:
            while True:
                try:
                    price = float(input(prompt))
                    if price < 0:
                        print("Price cannot be negative. Try again.")
                        continue
                    return int(price) if price == int(price) else price
                except ValueError:
                    print("Invalid input. Please enter a valid number.")
        except:
            print('Something went wrong (likely invalid input). Restarting program.')
            return
    def askTypeID():
        rows = showTypes()
        validIDs = [row[0] for row in rows]
        if not validIDs:
            return None
        while True:
            try:
                typeID = int(input("Enter the ticket type number: "))
                if typeID in validIDs:
                    return typeID
                print("No ticket type with that number.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    try:
        while True:
            print("\n===== SET TICKET PRICES =====")
            print("1. Display All Ticket Types")
            print("2. Change a Ticket Type Price")
            print("3. Add a New Ticket Type")
            print("4. Rename a Ticket Type")
            print("5. Back to Main Menu")
            choice = input("\nSelect an option: ").strip()

            if choice == "1":
                showTypes()

            elif choice == "2":
                typeID = askTypeID()
                if typeID is not None:
                    price = askPrice("Enter new price: $")
                    cur.execute("UPDATE ticketypes SET price = ? WHERE typeID = ?;",
                                (price, typeID))
                    connection.commit()
                    print("Ticket price updated.")

            elif choice == "3":
                typeName = input("Enter the new ticket type name: ").strip()
                if not typeName:
                    print("Name cannot be empty.")
                else:
                    price = askPrice("Enter the price: $")
                    cur.execute("INSERT INTO ticketypes (typeName, price) VALUES (?, ?);",
                                (typeName, price))
                    connection.commit()
                    print(f"{typeName} added.")

            elif choice == "4":
                typeID = askTypeID()
                if typeID is not None:
                    typeName = input("Enter the new name: ").strip()
                    if not typeName:
                        print("Name cannot be empty.")
                    else:
                        cur.execute("UPDATE ticketypes SET typeName = ? WHERE typeID = ?;",
                                    (typeName, typeID))
                        connection.commit()
                        print("Ticket type renamed.")

            elif choice == "5":
                break

            else:
                print("Invalid selection. Please try again.")
    finally:
        connection.close()