import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
cursor.execute("""SELECT candidate_id,COUNT(*) as total FROM votes GROUP BY candidate_id ORDER BY total DESC LIMIT 1""")
winner=cursor.fetchone()
if winner:
    cursor.execute("""SELECT candidate_name,party FROM candidates WHERE candidate_id=?""",(winner[0],))
    data=cursor.fetchone()
    print("\n==== WINNER ======")
    print("Candidate:",data[0])
    print("Party:",data[1])
    print("Votes:",winner[1])
else:
    print("No Votes Cast Yet")
conn.close()
