import sqlite3
def addNormalUser(dbPath, username, password):
    con = sqlite3.connect(dbPath)
    cur = con.cursor()
    cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    user_id = cur.lastrowid
    con.commit()
    con.close()
def addAdminUser(dbPath):
    username = input("Enter username for new admin account: ").strip()
    password = input("Enter password for new admin account: ").strip()
    con = sqlite3.connect(dbPath)
    cur = con.cursor()
    cur.execute("INSERT INTO users (username, password, isAdmin) VALUES (?, ?, 1)", (username, password))
    user_id = cur.lastrowid
    print(f"Admin user {username} created")
    con.commit()
    con.close()