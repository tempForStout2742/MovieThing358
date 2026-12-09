import sqlite3

#adjustable list of current movies playing
#name, showtimes?

#access 'movieTest.db'
#List of movies
# movieList =[]
# showings = []

# def addTime(time):

def addMovie(dbPath):
    try:
        con = sqlite3.connect(dbPath)
        cur = con.cursor()
        print('Enter movie title: ')
        #User input here title, save it to variable 'title'
        ti = input()
        # print(ti)
        print('Please enter runtime in minutes:')
        # Runtime must be entered as a positive integer.
        while True:
            try:
                rt = int(input())
                if rt > 0:
                    break
            except ValueError:
                print("Runtime must be a positive integer.")
        cur.execute("INSERT INTO movies (title, runtime) VALUES (?,?)", (ti,rt))
        print(f"Inserted movie titled: \"{ti}\" with runtime of {rt} minutes")
        con.commit()
        con.close()
        return
    except:
        print('Something went wrong (likely invalid input). Restarting program.')
        return