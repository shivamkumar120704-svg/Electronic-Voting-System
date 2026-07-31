import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()

name=input("Election Name: ")
start=input("Start Date(DD-MM-YYYY):")
end=input("End Date(DD-MM-YYYY):")

cursor.execute("""INSERT INTO election(election_name,start_date,end_date)VALUES(?,?,?)""",(name,start,end))
conn.commit()
conn.close()
print("Election Created Successfully!!")
