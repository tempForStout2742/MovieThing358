import sqlite3


class TicketPriceManager:

    DEFAULT_PRICES = {
        "Student": 8.00,
        "Other Adjustable": 10.00,
        "Senior": 7.00,
        "Adult": 12.00,
        "Child": 6.00,
    }

    def __init__(self, db_name="tickets.db"):
        self.conn = sqlite3.connect(db_name)


        # Do not run this, it will mess up the databse
        # We already have a fully formatted database, this makes a whole new table for something we already have
        # This also doesn't interact with the existing table, which is what it needs to do
        #  
        # self.create_table()

    # def create_table(self):
    #     """Create the table and seed default prices (only if missing)."""
    #     with self.conn:
    #         self.conn.execute(
    #             """
    #             CREATE TABLE IF NOT EXISTS ticket_prices (
    #                 category TEXT PRIMARY KEY,
    #                 price REAL NOT NULL
    #             )
    #             """
    #         )
    #         self.conn.executemany(
    #             "INSERT OR IGNORE INTO ticket_prices (category, price) VALUES (?, ?)",
    #             self.DEFAULT_PRICES.items(),
    #         )

    def display_menu(self):
        print("\n===== SET TICKET PRICES =====")
        print("0. Set Ticket Prices")
        print("1. Student Price")
        print("2. Other Adjustable Price")
        print("3. Price for Senior Ticket")
        print("4. Price for Adult Ticket")
        print("5. Price for Child Ticket")
        print("6. Display All Ticket Prices")
        print("7. Exit")

    def set_ticket_price(self, category):
        while True:
            try:
                new_price = float(input(f"Enter new price for {category}: $"))

                if new_price < 0:
                    print("Price cannot be negative. Try again.")
                else:
                    # Save to the database
                    with self.conn:
                        self.conn.execute(
                            "UPDATE ticket_prices SET price = ? WHERE category = ?",
                            (new_price, category),
                        )
                    print(f"{category} ticket price updated to ${new_price:.2f}")
                    break

            except ValueError:
                print("Invalid input. Please enter a valid number.")

    def display_prices(self):
        print("\n===== CURRENT TICKET PRICES =====")
        # Read from the database
        rows = self.conn.execute(
            "SELECT category, price FROM ticket_prices"
        ).fetchall()

        for category, price in rows:
            print(f"{category} Ticket: ${price:.2f}")

    def run(self):
        options = {
            "1": "Student",
            "2": "Other Adjustable",
            "3": "Senior",
            "4": "Adult",
            "5": "Child",
        }

        while True:
            self.display_menu()
            choice = input("\nSelect an option: ").strip()

            if choice == "0":
                print("Set Ticket Prices selected.")
                print("Choose a ticket category.")
            elif choice in options:
                self.set_ticket_price(options[choice])
            elif choice == "6":
                self.display_prices()
            elif choice == "7":
                print("Thank you! Exiting the program.")
                self.conn.close()
                break
            else:
                print("Invalid selection. Please try again.")


if __name__ == "__main__":
    manager = TicketPriceManager()
    manager.run()
