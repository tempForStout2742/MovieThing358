import sqlite3
def adminCheck(dbPath):
    con = sqlite3.connect(dbPath)
    cur = con.cursor()
    tries = 0
    auth = False

    while tries < 3:
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        with sqlite3.connect(dbPath) as connection:
            user = connection.execute(
                "SELECT isAdmin FROM users WHERE username = ? AND password = ?",
                (username, password)
            ).fetchone()

        if user is not None and user[0] == 1:
            auth = True
            con.close()
            return True

        tries += 1
        if tries < 3:
            print(f"Invalid credentials or user is not admin. {3-tries} attempts remaining")

    if not auth:
        print("Too many unsuccessful attempts. Exiting program.")
        con.close()
        quit()