import sqlite3
def normalAuth(dbPath):
    try:
        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        tries = 0
        while tries < 3:
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            user = cur.execute(
                "SELECT * FROM users WHERE username = ? AND password = ?",
                (username, password)
            ).fetchone()
            if user is not None:
                con.close()
                return user[0]
            tries += 1
            if tries < 3:
                print(f"Incorrect username or password. {3-tries} attempts remaining")

        print("Too many failed attempts.")
        con.close()
        return False
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return
def adminCheck(dbPath):
    try:
        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        tries = 0

        while tries < 3:
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            # with sqlite3.connect(dbPath) as connection:
            # user = connection.execute(
            user = cur.execute(
                "SELECT isAdmin FROM users WHERE username = ? AND password = ?",
                (username, password)
            ).fetchone()
            if user is not None and user[0] == 1:
                con.close()
                return True
            tries += 1
            if tries < 3:
                print(f"Invalid credentials or user is not admin. {3-tries} attempts remaining")

        print("Too many failed attempts")
        con.close()
        return False
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return