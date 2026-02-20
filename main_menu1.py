import tkinter as tk
from tkinter import messagebox
# Import modules for each feature in the member management system
from module1.insert_module1 import insert_form
from module1.search_module1 import search_form
from module1.update_module1 import update_form
from module1.delete_module1 import delete_form
from module1.report_module1 import report_form

def main_menu():
    # Create the main window
    root = tk.Tk()
    root.title("Anytime Fitness Gym - Member Management")
    root.geometry("400x400")

    # Title labels for the system
    tk.Label(root, text="Anytime Fitness Gym", font=("Arial", 18, "bold")).pack(pady=10)
    tk.Label(root, text="Member Management System", font=("Arial", 14)).pack(pady=5)

    # Buttons to open different forms for member operations
    tk.Button(root, text="Insert New Member", width=30, command=insert_form).pack(pady=8)
    tk.Button(root, text="Search Member", width=30, command=search_form).pack(pady=8)
    tk.Button(root, text="Update Member", width=30, command=update_form).pack(pady=8)
    tk.Button(root, text="Delete Member", width=30, command=delete_form).pack(pady=8)
    tk.Button(root, text="Generate Report", width=30, command=report_form).pack(pady=8)

    # Function to confirm before exiting the application
    def exit_app():
        if messagebox.askokcancel("Exit", "Do you really want to exit?"):
            root.destroy()

    # Exit button to close the application
    tk.Button(root, text="Exit", width=30, command=exit_app).pack(pady=20)

    # Run the main event loop to display the window
    root.mainloop()

# Run the main menu when the program starts
main_menu()
