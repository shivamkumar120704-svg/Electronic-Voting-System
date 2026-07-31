import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
cursor.execute("SELECT * FROM candidates")
rows=cursor.fetchall()
print("\nCandidate List\n")
for row in rows:
    print(row)
conn.close()