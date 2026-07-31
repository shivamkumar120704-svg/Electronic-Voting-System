import sqlite3
conn =sqlite3.connect("voting.db")
cursor=conn.cursor()
voter_id=input("Enter Voter ID: ")
name=input("Enter Name: ")
age=int(input("Enter Age: "))
if age<18:
    print("Not Eligible For Voting")
else:
    cursor.execute("Insert INTO voters(voter_id,name,age)VALUES(?,?,?)",(voter_id,name,age))
    conn.commit()
    print("Voter Rgistered Successfully!")
    from datetime import datetime
    with open ("logs.txt","a") as file:
        file.write(f"{datetime.now()} | Voter Registered | {voter_id} | {name}\n") 
conn.close()
