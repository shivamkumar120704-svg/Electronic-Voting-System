import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
cursor.execute("SELECT * FROM voters")
rows=cursor.fetchall()
print("\nRegistered Voters\n")
for row in rows:
    print(row)
conn.close()