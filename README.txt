--## Basic information for connecting to the database ##--
Some stuff about the database file
Download it, then access it with a python shell. 
To access it, paste the following lines:
import sqlite3
connection = sqlite3.connect("<Filepath>") #Replace <Filepath> with the file path for the db file (e.g., C:\\Users\\User1\\Downloads\\movieTest.db). Be sure to double the backslashes so they aren't interpreted as an escape character.
cur = connection.cursor()

To execute queries, use this:
cur.execute("<Put_your_SQL_query_here>;")
If your query has more than one line, use this:
cur.executescript("""
<Put_your_SQL_queries_here>;
<Put_your_SQL_queries_here>;
""")
Then use cur.fetchall() to display the output

--## Current full schema ##--
movies	CREATE TABLE movies (
    movieID INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    runtime INTEGER NOT NULL
)
screens	CREATE TABLE screens (
    screenID INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    seats INTEGER NOT NULL
)
showings	CREATE TABLE showings (
    showingID INTEGER PRIMARY KEY AUTOINCREMENT,
    movieID INTEGER REFERENCES movies(movieID),
    screenID INTEGER REFERENCES screens(screenID),
    ticketsleft INTEGER, 
    time VARCHAR(255))
tickets	CREATE TABLE tickets (
    ticketID INTEGER PRIMARY KEY AUTOINCREMENT,
    showingID INTEGER REFERENCES showings(showingID),
    userID INTEGER REFERENCES users(userID),
    quantity INTEGER,
    cost int, typeID INTEGER REFERENCES ticketypes(typeID))
ticketypes	CREATE TABLE ticketypes(
typeID integer PRIMARY KEY autoincrement,
typeName varchar(255) NOT NULL,
price integer
)
users   CREATE TABLE "users" (
	"userID"	INTEGER UNIQUE,
	"username"	VARCHAR(20) NOT NULL UNIQUE,
	"password"	VARCHAR(255) NOT NULL,
	"isadmin"	BOOLEAN DEFAULT 0,
	PRIMARY KEY("userID" AUTOINCREMENT)
)

--## Reference of a few useful commands ##--

Take a look at this if you're unfamiliar with SQL. https://www.w3schools.com/sql/sql_syntax.asp
If you're not sure what's wrong with the syntax of your query, just toss it into AI, it's very good at that. If you don't want to make an account or anything, Duck.ai is free online AI access run by duckduckgo.
It shouldn't be too bad to integrate this with the existing code, just add the execute function when the code needs to add or view something. 

To see the full CREATE TABLE statement for every table:
cur.execute("SELECT name, sql FROM sqlite_master WHERE type = 'table'")
for name, sql in cur.fetchall():
    print(sql)

To list the columns of one table:
cur.execute("PRAGMA table_info(<TABLE_NAME_HERE>)")
for cid, name, col_type, notnull, default, pk in cur.fetchall():
    print(name, col_type, "NOT NULL" if notnull else "", "PRIMARY KEY" if pk else "")

To list just the table names:
cur.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
print([row[0] for row in cur.fetchall()])
