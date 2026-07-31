import sqlite3
import csv

def menu():
    while True:
        print("\n" + "=" *50)
        print(" ELECTRONIC VOTING MANAGEMENT SYSTEM ")
        print("=" * 50)
        print("1. Register Voter")
        print("2. View Voters")
        print("3. Candidate List")
        print("4. Cast Vote")
        print("5. Election Results")
        print("6. Winner")
        print("7. Analytics")
        print("8. Admin Panel")
        print("9. Search Voter")
        print("10. Delete Voter")
        print("11. Dashboard")
        print("12. Election SETUP")
        print("13. Export Results CSV")
        print("14.E")

        choice=input("\nEnter Choice: ")
        if choice=="1":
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
                conn.close()
        elif choice=="2":
            conn=sqlite3.connect("voting.db")
            cursor=conn.cursor()
            cursor.execute("SELECT * FROM voters")
            rows=cursor.fetchall()
            print("\nRegistered Voters\n")
            for row in rows:
                print(row)
            conn.close()
        elif choice=="3":
            conn=sqlite3.connect("voting.db")
            cursor=conn.cursor()
            cursor.execute("SELECT * FROM candidates")
            rows=cursor.fetchall()
            print("\nCandidate List\n")
            for row in rows:
                print(row)
            conn.close()
        elif choice=="4":
            
          conn=sqlite3.connect("voting.db")
          cursor=conn.cursor()

          voter_id=input("Enter Voter ID: ")

          cursor.execute(
            "SELECT has_voted FROM voters WHERE voter_id=?",
                (voter_id,))
        

          data=cursor.fetchone()

          if data is None:
                print("Voter Not Found")

          elif data[0]==1:
                 print("You Have Already Voted")

          else:
                 print("\nCandidates:\n")

          cursor.execute("SELECT * FROM candidates")
          candidates=cursor.fetchall()

          for candidate in candidates:
                print(candidate)

          candidate_id=int(input("\nChoose Candidate ID: "))

          cursor.execute(
                 "INSERT INTO votes(voter_id,candidate_id) VALUES(?,?)",
                     (voter_id,candidate_id))
        

          cursor.execute(
                    "UPDATE voters SET has_voted=1 WHERE voter_id=?",
                 (voter_id,))
        

          conn.commit()
          print("Vote Cast Successfully!!!")

        elif choice=="5":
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
        elif choice=="6":
            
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
        elif choice=="7":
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
        elif choice=="8":
            username=input("Enter Admin Username: ")
            password=input("Enter admin Password: ")
            if username=="admin" and password=="1234":
                print("\nADMIN LOGIN SUCCESSFUL")
                print("1. Add Candidate")
                print("2. Remove Candidate")

                admin_choice=input("Enter Choice: ")
                if admin_choice=="1":
                    cid=int(input("Candidate ID: "))
                    cname=input("Candidate Name: ")
                    party=input("Party Name: ")

                    conn=sqlite3.connect("voting.db")
                    cursor=conn.cursor()
                    cursor.execute("INSERT INTO candidates VALUES(?,?,?)",(cid,cname,party))

                    conn.commit()
                    conn.close()
                    print("Candidate Added Successfully...")
                else:
                    print("INVALID CREDENTIALS>>>>")
        elif choice=="9":
            voter_id=input("Enter Voter ID: ")
            conn=sqlite3.connect("voting.db")
            cursor=conn.cursor()

            cursor.execute("SELECT * FROM voters WHERE voter_id=?",(voter_id,))
            voter=cursor.fetchone()
            if voter:
                print(voter)
            else:
                print("Voter Not Found!!")
            conn.close()
        elif choice=="10":
            voter_id=input("Enter Voter ID To Delete: ")
            conn=sqlite3.connect()
            cursor=conn.cursor()

            cursor.execute("DELETE FROM voters WHERE voter_id=?",(voter_id,))
            conn.commit()

            if cursor.rowcount>0:
                print("Voter Deleted Successfully!!")
            else:
                print("Voter Not Found!!")
            conn.close()
        elif choice=="11":
            conn=sqlite3.connect()
            cursor=conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM voters")
            total_voters=cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM candidates")
            total_candidates=cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM votes")
            total_votes=cursor.fetchone()[0]

            print("\n===== DASHBOARD ======")
            print("Total Voters:", total_voters)
            print("Total Candidates:", total_candidates)
            print("Total Votes Cast:", total_votes)
            conn.close()
        elif choice=="12":
            exec(open("election.py").read())
        elif choice=="13":
            exec(open("export_csv.py").read())
        elif choice=="14":
            print("Thank You For Using EVMS Designed By Shivam Kumar...")
            break

menu()




            


            
