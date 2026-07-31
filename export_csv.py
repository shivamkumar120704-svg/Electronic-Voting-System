import sqlite3
import csv

conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
cursor.execute("""SELECT c.candidate_id,c.candidate_name,c.party,COUNT(v.vote_id) as total_votes FROM candidates c LEFT JOIN votes v ON c.candidate_id=v.candidate_id GROUP BY c.candidate_id""")
data=cursor.fetchall()
with open("rersults.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Candidate ID","Candidate Name","Party","Votes"])

    writer.writerows(data)
conn.close()
print("Results Exported  Successfully")
print("File Saved As results.csv")