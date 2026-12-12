
import tkinter as tk
import timer
import tasks
import planner
import progress
# Create the main window for the application

root = tk.Tk()
root.title("FocusForge - Study Planner")
root.geometry("1000x650")
root.minsize(800, 500)

# Now lets set background color

root.configure(bg="#F4F5F7")

# Now part for the heading

heading = tk.Label(
    root,
    text="FocusForge",
    font=("Arial", 26, "bold"),
    fg="#1F2937",
    bg="#F4F5F7"
)

heading.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="Organize your work, Focus on your goals.",
    font=("Arial", 11),
    bg="#F4F5F7",
    fg="#6B7280"
)

subtitle.pack(pady=5)

# Now Dashboard

dashboard = tk.Frame(
    root,
    bg="#F4F5F7"
)

dashboard.pack(pady=30)

# Study Timer

timer_frame = tk.Frame(
    dashboard,
    bg="white",
    width=400,
    height=230
)

timer_frame.grid(row=0, column=0, padx=15, pady=10)
timer_frame.pack_propagate(False)

timer_title = tk.Label(
    timer_frame,
    text="Focus Timer",
    font=("Arial", 17, "bold"),
    bg="white",
    fg="#1F2937"
)

timer_title.pack(pady=10)

timer_time = tk.Label(
    timer_frame,
    text="25:00",
    font=("Arial", 35, "bold"),
    bg="white",
    fg="#D4AF37"
)

timer_time.pack(pady=3)

# Timer mode

timer_mode = tk.Label(
    timer_frame,
    text="Focus - Session 1",
    font=("Arial", 10),
    bg="white",
    fg="#6B7280"
)

timer_mode.pack(pady=2)

# Timer status

timer_status = tk.Label(
    timer_frame,
    text="Ready",
    font=("Arial", 10),
    bg="white",
    fg="#6B7280"
)

timer_status.pack(pady=2)

# Timer buttons

button_frame = tk.Frame(
    timer_frame,
    bg="white"
)

button_frame.pack(pady=5)

# Start button

start_button = tk.Button(
    button_frame,
    text="Start",
    command=lambda: timer.start_timer(
        root, timer_time, timer_mode, timer_status,
        progess_text, session_text
    ),
    bg="#1F2937",
    fg="white",
    width=8
)

start_button.grid(row=0, column=0, padx=5)

# Pause button

pause_button = tk.Button(
    button_frame,
    text="Pause",
    command=lambda: timer.stop_timer(timer_status),
    bg="#D4AF37",
    fg="white",
    width=8
)

pause_button.grid(row=0, column=1, padx=5)

# Reset button

reset_button = tk.Button(
    button_frame,
    text="Reset",
    command=lambda: timer.reset_timer(
        timer_time, timer_mode, timer_status
    ),
    bg="#6B7280",
    fg="white",
    width=8
)

reset_button.grid(row=0, column=2, padx=5)

# Task Manager Section

task_frame = tk.Frame(
    dashboard,
    bg="white",
    width=400,
    height=230
)

task_frame.grid(row=0, column=1, padx=15, pady=10)
task_frame.pack_propagate(False)

task_title = tk.Label(
    task_frame,
    text="My Tasks",
    font=("Arial", 17, "bold"),
    bg="white",
    fg="#1F2937"
)

task_title.pack(pady=8)

# add the task input section

task_input_frame = tk.Frame(
    task_frame,
    bg="white"
)

task_input_frame.pack(pady=5)

task_entry = tk.Entry(
    task_input_frame,
    font=("Arial", 11),
    width=23
)

task_entry.grid(row=0, column=0, padx=5)

# Now lets display the tasks

task_listbox = tk.Listbox(
    task_frame,
    font=("Arial", 11),
    width=42,
    height=4,
    bg="white",
    fg="#1F2937",
    selectbackground="#D4AF37"
)

task_listbox.pack(pady=5)
tasks.load_tasks(task_listbox)

# Add button

add_button = tk.Button(
    task_input_frame,
    text="Add",
    command=lambda: tasks.add_task(task_entry, task_listbox),
    bg="#1F2937",
    fg="white",
    width=6
)

add_button.grid(row=0, column=1, padx=5)

# Task action buttons

task_action_frame = tk.Frame(
    task_frame,
    bg="white"
)

task_action_frame.pack(pady=3)

# Complete button

complete_button = tk.Button(
    task_action_frame,
    text="Complete",
    command=lambda: tasks.mark_complete(task_listbox),
    bg="#15803D",
    fg="white",
    width=10
)

complete_button.grid(row=0, column=0, padx=5)

# Delete button

delete_button = tk.Button(
    task_action_frame,
    text="Delete",
    command=lambda: tasks.delete_task(task_listbox),
    bg="#DC2626",
    fg="white",
    width=10
)

delete_button.grid(row=0, column=1, padx=5)

#  Study progress

# Study Progress

progess_frame = tk.Frame(
    dashboard,
    bg="white",
    width=400,
    height=180
)

progess_frame.grid(row=1, column=0, padx=15, pady=10)
progess_frame.pack_propagate(False)

progess_title = tk.Label(
    progess_frame,
    text="Study Progress",
    font=("Arial", 17, "bold"),
    bg="white",
    fg="#1F2937"
)

progess_title.pack(pady=15)

# Load saved study progress

study_minutes, completed_sessions = progress.load_progress()

progess_text = tk.Label(
    progess_frame,
    text=f"Total Study Time: {study_minutes} minutes",
    font=("Arial", 12),
    bg="white",
    fg="#6B7280"
)

progess_text.pack(pady=8)

session_text = tk.Label(
    progess_frame,
    text=f"Completed Sessions: {completed_sessions}",
    font=("Arial", 12),
    bg="white",
    fg="#6B7280"
)

session_text.pack(pady=5)


# Daily Planner Section :)

planner_frame = tk.Frame(
    dashboard,
    bg="white",
    width= 400,
    height=250,
)

planner_frame.grid(row=1, column=1, padx=15, pady=10)
planner_frame.pack_propagate(False)


planner_title = tk.Label(
    planner_frame,
    text="Daily Planner",
    font=("Arial", 17, "bold"),
    bg="white",
    fg="#172937"
)


planner_title.pack(pady=8)

#Activity input

activity_entry = tk.Entry(
    planner_frame,
    font=("Arial", 11),
    width= 30
)

activity_entry.pack(pady=5)

#Activity list
activity_listbox = tk.Listbox(
    planner_frame,
    font=("Arial", 10),
    height=4,
    width= 40
)

activity_listbox.pack(pady=5)
# Load previously saved activities
planner.load_activities(activity_listbox)

#Button

add_activity_button = tk.Button(
    planner_frame,
    text="Add Activity",
    command=lambda: planner.add_activity(activity_entry, activity_listbox),
    bg="#1F2037",
    fg="white"
)

add_activity_button.pack(pady=3)

#Delete button

delete_activity_button = tk.Button(
    planner_frame,
    text="Delete Activity",
    command=lambda: planner.delete_activity(activity_listbox),
    bg="#DC2626",
    fg="white"
)

delete_activity_button.pack(pady=3)

# The application will run from this

root.mainloop()
