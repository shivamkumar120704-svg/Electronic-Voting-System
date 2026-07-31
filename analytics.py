import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
cursor.execute("SELECT COUNT(*) FROM voters")
total_voters=cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM voters WHERE has_voted=1")
voted=cursor.fetchone()[0]
if total_voters>0:
    turnout=(voted/total_voters)*100
else:
    turnout=0
print("\n====== TURNOUT REPORT ======")
print("Total Voters:",total_voters)
print("Votes Cast:",voted)
print("Turnout:",round(turnout, 2),"%")

conn.close()