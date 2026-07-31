
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sqlite3
def view_results():
    window = tk.Toplevel()
    window.title("Election Results")
    window.geometry("600x400")
    tree = ttk.Treeview(window,columns=("Name","Party","Total Votes"),show="headings")
    tree.heading("Name", text="Candidate Name")
    tree.heading("Party", text="Party")
    tree.heading("Total Votes", text="Total Votes")
    tree.pack(fill="both", expand=True)
    conn=sqlite3.connect("voting.db")
    cursor=conn.cursor()
    cursor.execute("""SELECT candidates.candidate_name,candidates.party,COUNT(votes.candidate_id) as total_votes FROM candidates LEFT JOIN votes ON candidates.candidate_id=votes.candidate_id GROUP BY candidates.candidate_id""")
    results=cursor.fetchall()
    for result in results:
        tree.insert("",tk.END,values=result)
    conn.close()
def cast_vote_gui():

    window = tk.Toplevel()

    window.title("Cast Vote")
    window.geometry("500x350")

    tk.Label(
        window,
        text="Enter Voter ID"
    ).pack(pady=5)

    voter_entry = tk.Entry(window)
    voter_entry.pack()

    tk.Label(
        window,
        text="Select Candidate"
    ).pack(pady=5)

    conn = sqlite3.connect("voting.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT candidate_id,candidate_name FROM candidates"
    )

    candidates = cursor.fetchall()

    conn.close()

    candidate_dict = {}

    candidate_names = []

    for cid,name in candidates:

        display = f"{cid} - {name}"

        candidate_dict[display] = cid

        candidate_names.append(display)

    selected_candidate = tk.StringVar()

    dropdown = ttk.Combobox(
        window,
        textvariable=selected_candidate,
        values=candidate_names,
        state="readonly"
    )

    dropdown.pack(pady=10)

    def vote():

        voter_id = voter_entry.get()

        if not voter_id:

            messagebox.showerror(
                "Error",
                "Enter Voter ID"
            )
            return

        conn = sqlite3.connect("voting.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT has_voted
            FROM voters
            WHERE voter_id=?
            """,
            (voter_id,)
        )

        data = cursor.fetchone()

        if data is None:

            messagebox.showerror(
                "Error",
                "Voter Not Found"
            )

            conn.close()
            return

        if data[0] == 1:

            messagebox.showwarning(
                "Warning",
                "You Have Already Voted"
            )

            conn.close()
            return

        candidate_id = candidate_dict[
            selected_candidate.get()
        ]

        cursor.execute(
            """
            INSERT INTO votes
            (voter_id,candidate_id)
            VALUES(?,?)
            """,
            (voter_id,candidate_id)
        )

        cursor.execute(
            """
            UPDATE voters
            SET has_voted=1
            WHERE voter_id=?
            """,
            (voter_id,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Vote Cast Successfully"
        )

        window.destroy()

    tk.Button(
        window,
        text="Vote",
        command=vote
    ).pack(pady=20)
def add_candidate():

    window = tk.Toplevel()

    window.title("Add Candidate")
    window.geometry("400x300")

    tk.Label(window,text="Candidate Name").pack(pady=5)

    name_entry = tk.Entry(window)
    name_entry.pack()

    tk.Label(window,text="Party Name").pack(pady=5)

    party_entry = tk.Entry(window)
    party_entry.pack()

    def save_candidate():

        try:

            conn = sqlite3.connect("voting.db")
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM candidates"
            )

            count = cursor.fetchone()[0]

            candidate_id = count + 1

            candidate_name = name_entry.get()
            party = party_entry.get()

            cursor.execute(
                """
                INSERT INTO candidates
                VALUES(?,?,?)
                """,
                (candidate_id,candidate_name,party)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                f"Candidate Added\nID: {candidate_id}"
            )

            window.destroy()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    tk.Button(
        window,
        text="Save Candidate",
        command=save_candidate
    ).pack(pady=10)
def view_voters():
    window = tk.Toplevel()
    window.title("Voter List")
    window.geometry("700x400")
    tree = ttk.Treeview(window,columns=("ID","Name","Age","Status"),show="headings")
    tree.heading("ID", text="Voter ID")
    tree.heading("Name", text="Name")
    tree.heading("Age", text="Age")
    tree.heading("Status", text="Has Voted")
    tree.pack(fill="both", expand=True)
    conn=sqlite3.connect("voting.db")
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM voters")
    rows=cursor.fetchall()
    for row in rows:
        tree.insert("",tk.END,values=row)
    conn.close()

def register_voter():
    window = tk.Toplevel()
    window.title("Register Voter")

    tk.Label(window, text="Name").pack()
    name_entry = tk.Entry(window)
    name_entry.pack()

    tk.Label(window, text="Age").pack()
    age_entry = tk.Entry(window)
    age_entry.pack()

    def save_voter():
        conn = sqlite3.connect("voting.db")
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM voters")
        count = cursor.fetchone()[0]

        voter_id = f"V{count+1:03d}"
        name = name_entry.get()
        try:
            age = int(age_entry.get())

            if age < 18:
                messagebox.showerror(
                    "Error",
                    "Voter must be 18 or older"
                )
                return
        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter a valid age"
            )
            return

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter a valid age")
    
 
        cursor.execute(
            "INSERT INTO voters VALUES(?,?,?,?)",
            (voter_id, name, age, 0)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", f"Voter Registered\nID: {voter_id}")
        window.destroy()

    tk.Button(window, text="Save", command=save_voter).pack(pady=10)
        

root=tk.Tk()

root.title("Electronic Voting Management System")
root.geometry("700x500")

title = tk.Label(root,text="Electronic Voting Management System",font=("Arial", 18, "bold"))
title.pack(pady=20)
btn1 = tk.Button(root,text="Register Voter",width=25,command = register_voter)
btn1.pack(pady=5)
btn2 = tk.Button(root,text="View Voters",width=25,command=view_voters)
btn2.pack(pady=5)
btn3 = tk.Button(root,text="Cast Vote",width=25 ,command=cast_vote_gui)
btn3.pack(pady=5)
btn4 = tk.Button(root,text="View Results",width=25,command=view_results)
btn4.pack(pady=5)
btn5 = tk.Button(root,text="Add Candidate",width=25,command=add_candidate)
btn5.pack(pady=5)
root.mainloop()
