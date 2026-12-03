import sqlite3
con = sqlite3.connect("C:\\Users\\fullera1722\\Downloads\\movieTest.db")
cur = con.cursor()
#adjustable list of current movies playing
#name, showtimes?

#access 'movieTest.db'
#List of movies
# movieList =[]
# showings = []

# def addTime(time):



def addMovie():
    print('Enter movie title: ')
    #User input here title, save it to variable 'title'
    ti = input()
    print(ti)
    print('Please enter runtime in minutes:')
    #User inputs runtime in minutes, set to var runtime
    rt = input()
    print(rt)
    cur.execute("INSERT INTO movies (title, runtime) VALUES (?,?)", (ti,rt))
    print("Inserted movie titled: ",ti," with runtime of",rt," minutes")

def printList():
    cur.execute("SELECT * FROM movies")
    cur.fetchall()
    
addMovie()
printList()
cur.close()
con.close()