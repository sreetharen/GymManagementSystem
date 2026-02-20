import tkinter as tk
from tkinter import scrolledtext, messagebox
import os

DATA_FILE = 'data1/members.txt'
REPORT_FILE = 'data1/member_report.txt'

def report_form():
    report_window = tk.Toplevel()
    report_window.title("Member Report")
    report_window.geometry("650x400")

    def display_records():
        # Check if data file exists
        if not os.path.exists(DATA_FILE):
            messagebox.showerror("Error", "Data file not found.")
            return

        # Read all lines from the data file
        with open(DATA_FILE, 'r') as f:
            lines = [line.rstrip('\n') for line in f.readlines()]

        # Clear previous displayed content
        display_area.delete('1.0', tk.END)

        # Show message if no records found
        if not lines:
            display_area.insert(tk.END, "No records found.\n")
            return

        # Group lines into member records (each record is 7 lines including separator)
        records = []
        record = []
        for line in lines:
            record.append(line)
            if line.strip() == "----------------------------------------":
                records.append(record)
                record = []
        if record:
            records.append(record)

        # Display header row in the text area
        header = f"{'ID':<10}{'Name':<20}{'Gender':<10}{'Phone':<15}{'Membership':<15}{'Start Date':<12}\n"
        display_area.insert(tk.END, header)
        display_area.insert(tk.END, "-" * 82 + "\n")

        # Extract and display each field from records in a formatted table
        for rec in records:
            if len(rec) < 7:
                continue  # Skip incomplete records
            try:
                member_id = rec[0].split(":", 1)[1].strip()
                name = rec[1].split(":", 1)[1].strip()
                gender = rec[2].split(":", 1)[1].strip()
                phone = rec[3].split(":", 1)[1].strip()
                membership = rec[4].split(":", 1)[1].strip()
                start_date = rec[5].split(":", 1)[1].strip()
            except IndexError:
                continue  # Skip malformed records

            # Insert formatted member info into the text display area
            display_area.insert(tk.END,
                                f"{member_id:<10}{name:<20}{gender:<10}{phone:<15}{membership:<15}{start_date:<12}\n")

    def export_report():
        # Similar logic as display_records to export data into a report file
        if not os.path.exists(DATA_FILE):
            messagebox.showerror("Error", "Data file not found.")
            return

        with open(DATA_FILE, 'r') as f:
            lines = [line.rstrip('\n') for line in f.readlines()]

        if not lines:
            messagebox.showinfo("Info", "No records to export.")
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

        try:
            # Open report file for writing formatted member info
            with open(REPORT_FILE, 'w') as f:
                # Write header
                f.write(f"{'ID':<10}{'Name':<20}{'Gender':<10}{'Phone':<15}{'Membership':<15}{'Start Date':<12}\n")
                f.write("-" * 82 + "\n")
                for rec in records:
                    if len(rec) < 7:
                        continue
                    try:
                        member_id = rec[0].split(":", 1)[1].strip()
                        name = rec[1].split(":", 1)[1].strip()
                        gender = rec[2].split(":", 1)[1].strip()
                        phone = rec[3].split(":", 1)[1].strip()
                        membership = rec[4].split(":", 1)[1].strip()
                        start_date = rec[5].split(":", 1)[1].strip()
                    except IndexError:
                        continue
                    # Write each member's info as a formatted line
                    f.write(f"{member_id:<10}{name:<20}{gender:<10}{phone:<15}{membership:<15}{start_date:<12}\n")
            messagebox.showinfo("Success", f"Report exported to {REPORT_FILE}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export report:\n{str(e)}")

    # Text widget with scrollbar for displaying member records
    display_area = scrolledtext.ScrolledText(report_window, width=90, height=15)
    display_area.pack(pady=10)

    # Buttons to display records on the screen and export report to file
    tk.Button(report_window, text="Display All Records", command=display_records).pack(pady=5)
    tk.Button(report_window, text="Export Report to File", command=export_report).pack(pady=5)
