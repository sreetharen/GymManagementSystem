import tkinter as tk
from tkinter import messagebox
import os

DATA_FILE = 'data1/members.txt'

def search_form():
    def search_members():
        query = entry.get().strip().lower()  # Get the search query, convert to lowercase for case-insensitive search
        if not os.path.exists(DATA_FILE):  # Check if data file exists
            messagebox.showinfo("Info", "No members data found.")
            return
        with open(DATA_FILE, 'r') as file:
            lines = file.readlines()  # Read all lines from the file

        text_area.delete('1.0', tk.END)  # Clear previous search results in the text area

        # Group lines into member records; each record ends with the separator line
        records = []
        record = []
        for line in lines:
            record.append(line)
            if line.strip() == "----------------------------------------":
                records.append(record)  # Add the complete record to the list
                record = []  # Reset for next record

        # Filter records containing the query in any line (case-insensitive)
        found_records = [r for r in records if any(query in l.lower() for l in r)]

        if found_records:
            # Display all matching records in the text area
            for rec in found_records:
                for line in rec:
                    text_area.insert(tk.END, line)
                text_area.insert(tk.END, "\n")  # Add extra line space between records
        else:
            # Show message if no records match the search query
            text_area.insert(tk.END, "No matching records found.")

    window = tk.Tk()
    window.title("Search Members")

    tk.Label(window, text="Enter Member Id").pack(pady=(10, 0))

    entry = tk.Entry(window, width=40)
    entry.pack(pady=5)

    search_button = tk.Button(window, text="Search", command=search_members)
    search_button.pack(pady=5)

    text_area = tk.Text(window, width=60, height=20)
    text_area.pack(pady=10)

    window.mainloop()
