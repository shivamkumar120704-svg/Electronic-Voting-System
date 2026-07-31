import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
candidates=[(1,"Narender Modi","BJP"),(2,"Rahul Gandhi","Congress"),(3,"Arvind Kejriwaal","AAP"),(4,"Akhilesh Yadav","SP"),(5,"Mayawati","BSP"),(6,"Mamta Banerjee","TMC"),(7,"Vijay Thalapathy","Communist Party"),(8,"Lalu Yadav","RJD"),(9,"Shivam Kumar&Shivani Kumari","RRP"),(10,"Sarthak Goswami","CJP")]
cursor.executemany("INSERT OR IGNORE INTO candidates VALUES(?,?,?)",candidates)
conn.commit()
conn.close()
print("Candidates Added Successfully!!")
from datetime import datetime
with open("logs.txt","a") as file:
    file.write("{datetime.now()} | Candidate Added | {cname}\n")