import tkinter as tk
from tkinter import messagebox
import os
import re
from datetime import datetime

DATA_FILE = 'data1/members.txt'

def is_valid_member_id(member_id):
    # Validate format: 'A' + exactly 3 digits (e.g., A001)
    return re.fullmatch(r"A\d{3}", member_id) is not None

def is_valid_name(name):
    # Name allows only letters and spaces
    return re.fullmatch(r"[A-Za-z ]+", name) is not None

def is_valid_gender(gender):
    return gender.lower() in ['male', 'female']

def is_valid_phone(phone):
    # Phone must be 10-12 digits only
    return re.fullmatch(r"\d{10,12}", phone) is not None

def is_valid_membership_type(mtype):
    return mtype.lower() in ['daily', 'monthly', 'annual']

def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def update_form():
    update = tk.Toplevel()
    update.title("Update Member")
    update.geometry("400x550")

    # Input for Member ID to find
    tk.Label(update, text="Enter Member ID to update:").pack(pady=5)
    id_entry = tk.Entry(update)
    id_entry.pack()

    details_frame = tk.Frame(update)
    details_frame.pack(pady=10)
    details_frame.pack_forget()  # Hide details until member found

    # Detail fields for member info
    tk.Label(details_frame, text="Name:").pack(pady=5)
    name_entry = tk.Entry(details_frame)
    name_entry.pack()

    tk.Label(details_frame, text="Gender (Male/Female):").pack(pady=5)
    gender_entry = tk.Entry(details_frame)
    gender_entry.pack()

    tk.Label(details_frame, text="Phone Number:").pack(pady=5)
    phone_entry = tk.Entry(details_frame)
    phone_entry.pack()

    tk.Label(details_frame, text="Membership Type (Daily/Monthly/Annual):").pack(pady=5)
    type_entry = tk.Entry(details_frame)
    type_entry.pack()

    tk.Label(details_frame, text="Start Date (YYYY-MM-DD):").pack(pady=5)
    date_entry = tk.Entry(details_frame)
    date_entry.pack()

    current_member_record = None  # Store current member's record lines

    def find_member():
        nonlocal current_member_record
        member_id_to_find = id_entry.get().strip().lower()
        if not member_id_to_find:
            messagebox.showerror("Error", "Please enter Member ID.")
            return

        try:
            with open(DATA_FILE, 'r') as f:
                lines = [line.rstrip('\n') for line in f.readlines()]
        except FileNotFoundError:
            messagebox.showerror("Error", "Data file not found.")
            return

        # Group file lines into records separated by delimiter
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
        for rec in records:
            if rec and rec[0].lower().startswith("member id"):
                rec_member_id = rec[0].split(":", 1)[1].strip().lower()
                if rec_member_id == member_id_to_find:
                    # Helper to get field value by label
                    def get_field_value(record, field_name):
                        for line in record:
                            if line.lower().startswith(field_name.lower()):
                                return line.split(":", 1)[1].strip()
                        return ""

                    # Populate detail fields
                    name_entry.delete(0, tk.END)
                    name_entry.insert(0, get_field_value(rec, "Name"))

                    gender_entry.delete(0, tk.END)
                    gender_entry.insert(0, get_field_value(rec, "Gender"))

                    phone_entry.delete(0, tk.END)
                    phone_entry.insert(0, get_field_value(rec, "Phone Number"))

                    type_entry.delete(0, tk.END)
                    type_entry.insert(0, get_field_value(rec, "Membership Type"))

                    date_entry.delete(0, tk.END)
                    date_entry.insert(0, get_field_value(rec, "Start Date"))

                    current_member_record = rec
                    details_frame.pack()  # Show details for editing
                    found = True
                    break

        if not found:
            messagebox.showinfo("Not Found", "Member ID not found.")
            details_frame.pack_forget()
            current_member_record = None

    def save_update():
        nonlocal current_member_record
        if not current_member_record:
            messagebox.showerror("Error", "No member selected for update.")
            return

        member_id = id_entry.get().strip()
        name = name_entry.get().strip()
        gender = gender_entry.get().strip()
        phone = phone_entry.get().strip()
        membership_type = type_entry.get().strip()
        start_date = date_entry.get().strip()

        # Validate inputs before saving
        if not all([member_id, name, gender, phone, membership_type, start_date]):
            messagebox.showerror("Error", "All fields must be filled.")
            return
        if not is_valid_member_id(member_id):
            messagebox.showerror("Error", "Member ID must be 'A' followed by 3 digits (e.g., A001).")
            return
        if not is_valid_name(name):
            messagebox.showerror("Error", "Name must contain only letters and spaces.")
            return
        if not is_valid_gender(gender):
            messagebox.showerror("Error", "Gender must be 'Male' or 'Female'.")
            return
        if not is_valid_phone(phone):
            messagebox.showerror("Error", "Phone number must be 10-12 digits.")
            return
        if not is_valid_membership_type(membership_type):
            messagebox.showerror("Error", "Membership type must be 'Daily', 'Monthly', or 'Annual'.")
            return
        if not is_valid_date(start_date):
            messagebox.showerror("Error", "Start Date must be in YYYY-MM-DD format.")
            return

        # Reload all records and update the current one
        try:
            with open(DATA_FILE, 'r') as f:
                lines = [line.rstrip('\n') for line in f.readlines()]
        except FileNotFoundError:
            messagebox.showerror("Error", "Data file not found.")
            return

        records = []
        record = []
        for line in lines:
            record.append(line)
            if line.strip() == "----------------------------------------":
                records.append(record)
                record = []
        if record:
            records.append(record)

        new_records = []
        for rec in records:
            if rec == current_member_record:
                new_record = [
                    f"Member ID       : {member_id}",
                    f"Name            : {name}",
                    f"Gender          : {gender.capitalize()}",
                    f"Phone Number    : {phone}",
                    f"Membership Type : {membership_type.capitalize()}",
                    f"Start Date      : {start_date}",
                    "----------------------------------------"
                ]
                new_records.append(new_record)
            else:
                new_records.append(rec)

        # Write all updated records back to file
        try:
            with open(DATA_FILE, 'w') as f:
                for rec in new_records:
                    for line in rec:
                        f.write(line + '\n')
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save updates: {str(e)}")
            return

        messagebox.showinfo("Success", "Member updated successfully!")
        update.destroy()

    tk.Button(update, text="Find Member", command=find_member).pack(pady=10)
    tk.Button(update, text="Save Update", command=save_update).pack(pady=10)
