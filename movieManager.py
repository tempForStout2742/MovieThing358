import sqlite3

#adjustable list of current movies playing
#name, showtimes?

#access 'movieTest.db'
#List of movies
# movieList =[]
# showings = []

# def addTime(time):



def addMovie(dbPath):
    con = sqlite3.connect(dbPath)
    cur = con.cursor()
    print('Enter movie title: ')
    #User input here title, save it to variable 'title'
    ti = input()
    # print(ti)
    print('Please enter runtime in minutes:')
    #User inputs runtime in minutes, set to var runtime
    rt = input()
    # print(rt)
    cur.execute("INSERT INTO movies (title, runtime) VALUES (?,?)", (ti,rt))
    print(f"Inserted movie titled: \"{ti}\" with runtime of {rt} minutes")
    con.commit()
    con.close()
    return