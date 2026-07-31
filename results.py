import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
cursor.execute("""SELECT candidates.candidate_name,candidates.party,COUNT(votes.candidate_id) as total_votes FROM candidates LEFT JOIN votes ON candidates.candidate_id=votes.candidate_id GROUP BY candidates.candidate_id""")
results=cursor.fetchall()
print("\n==== ELECTION RESULTS  =======\n")
for row in results:
    print(f"Candidate: {row[0]}")
    print(f"Party:{row[1]}")
    print(f"Votes:{row[2]}")
    print("--------------------------")
conn.close()
