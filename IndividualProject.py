# This imports tkinter so we can create windows, buttons, labels, and other GUI elements
import tkinter as tk

# This allows us to show popup messages like warnings or alerts
from tkinter import messagebox

# This is used to measure time (for the study timer)
import time

# This allows us to save and load data into a CSV file
import csv

# This helps check if a file exists on the computer
import os

# This variable will store the time when the timer starts
start_time = None

# This keeps track of total study time
total_time = 0

# This dictionary stores how much time is spent on each subject
study_data = {}

# This variable stores the study goal set by the user
goal_time = 0


# This function starts the timer when the user clicks "Start"
def start_timer():
    global start_time

    # Get the subject entered by the user and remove extra spaces
    subject = subject_entry.get().strip()

    # If the subject is empty, show a warning message
    if subject == "":
        messagebox.showwarning("Missing Subject", "Please enter a subject before starting.")
        return

    # If the timer is already running, do not start again
    if start_time is not None:
        messagebox.showinfo("Timer Running", "The timer is already running.")
        return

    # Save the current time as the start time
    start_time = time.time()

    # Update the status label to show which subject is being studied
    status_label.config(text=f"Studying: {subject}")


# This function stops the timer and calculates study time
def stop_timer():
    global start_time, total_time

    # If the timer was not started, show a warning
    if start_time is None:
        messagebox.showwarning("Timer Not Started", "Please start the timer first.")
        return

    # Get the subject name
    subject = subject_entry.get().strip()

    # Get the current time
    end_time = time.time()

    # Calculate how long the session lasted
    session_time = end_time - start_time

    # Add session time to total time
    total_time += session_time

    # Store the time under the subject in the dictionary
    if subject in study_data:
        study_data[subject] += session_time
    else:
        study_data[subject] = session_time

    # Add the session to the listbox so the user can see it
    log_list.insert(tk.END, f"{subject}: {round(session_time, 2)} sec")

    # Update the total time label
    total_label.config(text=f"Total Time: {round(total_time, 2)} sec")

    # Check if the user reached their goal
    check_goal()

    # Update the summary (most and least studied subject)
    update_summary()

    # Reset the timer
    start_time = None

    # Update the status label
    status_label.config(text="Timer Stopped")


# This function clears all study data and resets everything
def clear_log():
    global total_time, start_time, study_data

    # Remove all items from the listbox
    log_list.delete(0, tk.END)

    # Reset all stored values
    total_time = 0
    start_time = None
    study_data = {}

    # Reset labels
    total_label.config(text="Total Time: 0 sec")
    summary_label.config(text="Summary: No study data yet")
    status_label.config(text="Log Cleared")


# This function saves study data into a CSV file
def save_data():
    # If there is no data, show a message
    if not study_data:
        messagebox.showinfo("No Data", "There is no study data to save.")
        return

    # Open a file called study_sessions.csv in write mode
    with open("study_sessions.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Write column headers
        writer.writerow(["Subject", "Total Seconds"])

        # Write each subject and its total time
        for subject, seconds in study_data.items():
            writer.writerow([subject, round(seconds, 2)])

    # Update status and show confirmation
    status_label.config(text="Data saved to study_sessions.csv")
    messagebox.showinfo("Saved", "Study data saved successfully.")


# This function loads study data from a CSV file
def load_data():
    global total_time, study_data

    # Check if the file exists
    if not os.path.exists("study_sessions.csv"):
        messagebox.showwarning("File Missing", "No saved file found.")
        return

    # Reset data before loading
    study_data = {}
    total_time = 0
    log_list.delete(0, tk.END)

    # Open the file and read it
    with open("study_sessions.csv", "r") as file:
        reader = csv.reader(file)

        # Skip the header row
        next(reader)

        # Read each row
        for row in reader:
            subject = row[0]
            seconds = float(row[1])

            # Store the data
            study_data[subject] = seconds
            total_time += seconds

            # Show the data in the listbox
            log_list.insert(tk.END, f"{subject}: {seconds} sec")

    # Update total time label
    total_label.config(text=f"Total Time: {round(total_time, 2)} sec")

    # Update summary
    update_summary()

    # Update status
    status_label.config(text="Data loaded from file")


# This function allows the user to set a study goal
def set_goal():
    global goal_time

    # Get the goal entered by the user
    goal_text = goal_entry.get().strip()

    # If empty, show warning
    if goal_text == "":
        messagebox.showwarning("Missing Goal", "Please enter a goal in seconds.")
        return

    try:
        # Convert input into a number
        goal_time = float(goal_text)

        # Update status
        status_label.config(text=f"Goal set to {goal_time} sec")

    except ValueError:
        # Show error if input is not a number
        messagebox.showerror("Invalid Input", "Goal must be a number.")


# This function checks if the goal is reached
def check_goal():
    if goal_time > 0:
        if total_time >= goal_time:
            messagebox.showinfo("Goal Reached", "Congratulations! You reached your study goal.")


# This function shows which subject is studied the most and least
def update_summary():
    # If no data, show message
    if not study_data:
        summary_label.config(text="Summary: No study data yet")
        return

    # Find subject with highest and lowest time
    most_studied = max(study_data, key=study_data.get)
    least_studied = min(study_data, key=study_data.get)

    # Display result
    summary_text = f"Most Studied: {most_studied} | Least Studied: {least_studied}"
    summary_label.config(text=summary_text)


# Create the main window
root = tk.Tk()

# Set window title
root.title("Smart Study Tracker")

# Set window size
root.geometry("500x550")


# Title label at the top
title_label = tk.Label(root, text="Smart Study Tracker", font=("Arial", 16))
title_label.pack(pady=10)


# Label asking user to enter subject
subject_label = tk.Label(root, text="Enter Subject:")
subject_label.pack()

# Input box for subject
subject_entry = tk.Entry(root, width=30)
subject_entry.pack(pady=5)


# Label for goal
goal_label = tk.Label(root, text="Enter Study Goal (seconds):")
goal_label.pack()

# Input box for goal
goal_entry = tk.Entry(root, width=20)
goal_entry.pack(pady=5)

# Button to set goal
goal_button = tk.Button(root, text="Set Goal", command=set_goal)
goal_button.pack(pady=5)


# Start button
start_button = tk.Button(root, text="Start", width=15, command=start_timer)
start_button.pack(pady=5)

# Stop button
stop_button = tk.Button(root, text="Stop", width=15, command=stop_timer)
stop_button.pack(pady=5)

# Clear log button
clear_button = tk.Button(root, text="Clear Log", width=15, command=clear_log)
clear_button.pack(pady=5)

# Save data button
save_button = tk.Button(root, text="Save Data", width=15, command=save_data)
save_button.pack(pady=5)

# Load data button
load_button = tk.Button(root, text="Load Data", width=15, command=load_data)
load_button.pack(pady=5)


# Listbox to display study sessions
log_list = tk.Listbox(root, width=45, height=10)
log_list.pack(pady=10)


# Label showing total time
total_label = tk.Label(root, text="Total Time: 0 sec")
total_label.pack(pady=5)

# Label showing summary (most/least studied)
summary_label = tk.Label(root, text="Summary: No study data yet", wraplength=450)
summary_label.pack(pady=5)

# Label showing status
status_label = tk.Label(root, text="Status: Ready")
status_label.pack(pady=5)


# Run the application
root.mainloop()