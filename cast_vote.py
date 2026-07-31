import sqlite3
conn=sqlite3.connect("voting.db")
cursor=conn.cursor()
voter_id=input("Enter Voter ID: ")
cursor.execute("SELECT has_voted FROM voters WHERE voter_id=?",(voter_id,))
data=cursor.fetchone()
if data is None:
    print("Voter Not Found")
elif data[0]==1:
    print("You Have Already Voted")
else:
    print("\nCandidates:\n")
    cursor.execute("SELECT * FROM candidates")
    cursor.execute("SELECT status FROM election_status")
    status=cursor.fetchone()[0]
    if status=="CLOSED":
        print("Election Closed")
    candidates=cursor.fetchall()
    for candidate in candidates:
        print(candidate[0],candidate[1],candidate[2],candidate[3],candidate[4],candidate[5],candidate[6],candidate[7],candidate[8],candidate[9])
        candidate_id=int(input("\nChoose Candidate ID: "))
        cursor.execute("""INSERT INTO votes(voter_id,candidate_id)VALUES(?,?)""",(voter_id,candidate_id))
        cursor.execute("""UPDATE voters SET has_voted=1 WHERE voter_id=?""",(voter_id))
        conn.commit()
        print("vote Casted Successfully!!!")
        from datetime import datetime
        with open("logs.txt","a") as file:
            file.write(f"{datetime.now()} | Vote Cast | {voter_id} -> {candidate_id}\n")
conn.close()