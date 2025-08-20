import sqlite3

conn = sqlite3.connect("database.db")

with open("schema.sql") as f:
    conn.executescript(f.read())


conn.execute("INSERT INTO posts (title,content) VALUES(?,?)",("First post","Hi lorem ipsum dolor"))
conn.execute("INSERT INTO posts (title,content) VALUES(?,?)",("second post","Hi lorem ipsum dolor"))
conn.execute("INSERT INTO posts (title,content) VALUES(?,?)",("third post","Hi lorem ipsum dolor"))





conn.commit()
conn.close()