import tkinter as tk
from tkinter import messagebox
import os

DATA_FILE = 'data1/members.txt' 

def delete_form():
    delete_window = tk.Toplevel()
    delete_window.title("Delete Member")
    delete_window.geometry("350x250")

    tk.Label(delete_window, text="Enter Member ID to delete:").pack(pady=10)
    id_entry = tk.Entry(delete_window)
    id_entry.pack()

    def delete_member():
        member_id_to_delete = id_entry.get().strip().lower()
        if not member_id_to_delete:
            messagebox.showerror("Error", "Please enter a Member ID.")
            return

        if not os.path.exists(DATA_FILE):
            messagebox.showerror("Error", "Data file not found.")
            return

        # Read all lines from the data file
        with open(DATA_FILE, 'r') as f:
            lines = [line.rstrip('\n') for line in f.readlines()]

        # Group lines into member records (7 lines per record)
        records = []
        record = []
        for line in lines:
            record.append(line)
            if line.strip() == "----------------------------------------":
                records.append(record)
                record = []
        if record:
            records.append(record)

        found = False
        member_name = ""

        new_records = []
        for rec in records:
            if not rec:
                continue
            try:
                # Extract member ID from the first line of the record
                rec_id = rec[0].split(":")[1].strip().lower()
            except IndexError:
                continue

            if rec_id == member_id_to_delete:
                found = True
                try:
                    # Extract member name for confirmation message
                    member_name = rec[1].split(":")[1].strip()
                except IndexError:
                    member_name = ""
                # Skip adding this record to new_records to delete it
                continue
            new_records.append(rec)

        # Show message if member not found
        if not found:
            messagebox.showinfo("Not Found", "Member ID not found.")
            return

        # Confirm deletion with member name and ID
        confirm = messagebox.askokcancel(
            "Confirm Delete",
            f"Are you sure you want to delete member '{member_name}' (ID: {member_id_to_delete.upper()})?"
        )
        if not confirm:
            return

        # Write remaining records back to the file, effectively deleting the member
        with open(DATA_FILE, 'w') as f:
            for rec in new_records:
                for line in rec:
                    f.write(line + '\n')

        messagebox.showinfo("Success", "Member deleted successfully!")
        delete_window.destroy()

    tk.Button(delete_window, text="Delete Member", command=delete_member).pack(pady=20)
