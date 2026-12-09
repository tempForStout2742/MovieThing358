import sqlite3
def addNormalUser(dbPath):
    try:
        username = input("Enter username for new account: ").strip()
        checkPass = False
        password = True
        while password != checkPass:
            password = input("Enter password for new account: ").strip()
            checkPass = input('Confirm password: ').strip()
            if password != checkPass:
                print("Passwords do not match. Please try again.")

        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        user_id = cur.lastrowid
        con.commit()
        con.close()
        return user_id
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return
def addAdminUser(dbPath):
    try:
        username = input("Enter username for new admin account: ").strip()
        checkPass = False
        password = True
        while password != checkPass:
            password = input("Enter password for new account: ").strip()
            checkPass = input('Confirm password: ').strip()
            if password != checkPass:
                print("Passwords do not match. Please try again.")
        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        cur.execute("INSERT INTO users (username, password, isAdmin) VALUES (?, ?, 1)", (username, password))
        user_id = cur.lastrowid
        print(f"Admin user {username} created")
        con.commit()
        con.close()
        return user_id
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return