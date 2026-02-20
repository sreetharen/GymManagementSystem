import tkinter as tk
from tkinter import messagebox
import os
import re
from datetime import datetime

DATA_FILE = "data1/members.txt"

def save_member(member_id, name, gender, phone, membership_type, start_date):
    formatted = (
        f"Member ID       : {member_id}\n"
        f"Name            : {name}\n"
        f"Gender          : {gender}\n"
        f"Phone Number    : {phone}\n"
        f"Membership Type : {membership_type}\n"
        f"Start Date      : {start_date}\n"
        "----------------------------------------\n"
    )
    with open(DATA_FILE, 'a') as file:
        file.write(formatted)
    messagebox.showinfo("Success", "Member added successfully!")

def is_unique_member_id(member_id):
    if not os.path.exists(DATA_FILE):
        return True  # No file means no duplicates yet
    with open(DATA_FILE, 'r') as f:
        lines = f.readlines()

    # Each member record is 7 lines: 6 info lines + 1 separator line
    for i in range(0, len(lines), 7):
        if i >= len(lines):
            break
        line = lines[i].strip()
        if line.startswith("Member ID       : "):
            existing_id = line.split(":")[1].strip()
            if existing_id.lower() == member_id.lower():
                return False  # Duplicate found
    return True

def is_valid_member_id(member_id):
    # Must start with 'A' followed by exactly 3 digits, e.g., A001
    return re.fullmatch(r"A\d{3}", member_id) is not None

def is_valid_gender(gender):
    return gender.lower() in ['male', 'female']

def is_valid_phone(phone):
    # Must be digits only, length 10-12
    return re.fullmatch(r"\d{10,12}", phone) is not None

def is_valid_membership_type(mtype):
    return mtype.lower() in ['daily', 'monthly', 'annual']

def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def insert_form():
    insert = tk.Toplevel()
    insert.title("Insert New Member")
    insert.geometry("400x500")

    # Member ID
    tk.Label(insert, text="Member ID:").pack(pady=5)
    id_entry = tk.Entry(insert)
    id_entry.pack()

    # Name
    tk.Label(insert, text="Name:").pack(pady=5)
    name_entry = tk.Entry(insert)
    name_entry.pack()

    # Gender
    tk.Label(insert, text="Gender (Male/Female):").pack(pady=5)
    gender_entry = tk.Entry(insert)
    gender_entry.pack()

    # Phone
    tk.Label(insert, text="Phone Number:").pack(pady=5)
    phone_entry = tk.Entry(insert)
    phone_entry.pack()

    # Membership Type
    tk.Label(insert, text="Membership Type (Daily/Monthly/Annual):").pack(pady=5)
    membership_entry = tk.Entry(insert)
    membership_entry.pack()

    # Start Date
    tk.Label(insert, text="Start Date (YYYY-MM-DD):").pack(pady=5)
    date_entry = tk.Entry(insert)
    date_entry.pack()

    def submit():
        member_id = id_entry.get().strip()
        name = name_entry.get().strip()
        gender = gender_entry.get().strip()
        phone = phone_entry.get().strip()
        membership_type = membership_entry.get().strip()
        start_date = date_entry.get().strip()

        # Validate all fields are filled
        if not all([member_id, name, gender, phone, membership_type, start_date]):
            messagebox.showerror("Error", "All fields are required.")
            return

        if not is_valid_member_id(member_id):
            messagebox.showerror("Error", "Member ID must start with 'A' followed by exactly 3 digits (e.g., A001).")
            return

        if not name.replace(' ', '').isalpha():
            messagebox.showerror("Error", "Name must contain only letters and spaces.")
            return

        if not is_valid_gender(gender):
            messagebox.showerror("Error", "Gender must be 'Male' or 'Female'.")
            return

        if not is_valid_phone(phone):
            messagebox.showerror("Error", "Phone number must be 10 to 12 digits.")
            return

        if not is_valid_membership_type(membership_type):
            messagebox.showerror("Error", "Membership type must be 'Daily', 'Monthly', or 'Annual'.")
            return

        if not is_valid_date(start_date):
            messagebox.showerror("Error", "Start Date must be in YYYY-MM-DD format.")
            return
        if not is_unique_member_id(member_id):
            messagebox.showerror("Error", "Member ID already exists. Please enter a unique Member ID.")
            return


        # Save data formatted
        save_member(member_id, name, gender.capitalize(), phone, membership_type.capitalize(), start_date)
        insert.destroy()

    tk.Button(insert, text="Submit", command=submit).pack(pady=20)
