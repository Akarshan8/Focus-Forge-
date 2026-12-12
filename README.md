 FocusForge – Study Planner

Focus Better. Plan Smarter. Achieve More.

FocusForge is a Python-based desktop study planner designed to help students organize their daily routines, manage tasks, stay focused, and track their study progress.

#Features

- **Pomodoro Timer:** Focus and break sessions to support productive studying.
- **Task Manager:** Add, complete, and delete study tasks.
- **Daily Planner:** Organize and manage daily activities.
- **Study Progress:** Track total study time and completed focus sessions.
- **Data Storage:** Save tasks, activities, and study progress locally using JSON files.

 Technologies Used

- Python
- Tkinter – Graphical User Interface
- JSON – Local Data Storage

 Project Structure

```text
FocusForge/
│
├── main.py
├── timer.py
├── tasks.py
├── planner.py
├── progress.py
├── storage.py
├── .gitignore
└── README.md
```

 Getting Started

Requirements

- Python 3 installed
- Windows, macOS, or Linux
- Tkinter (usually included with standard Python installations)

 Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/FocusForge.git
```

2. Open the project folder:

```bash
cd FocusForge
```

3. Run the application:

```bash
python main.py
```

# Data Storage

FocusForge uses a local JSON file named `focusforge_data.json` to store:

- Study tasks
- Daily activities
- Total study minutes
- Completed focus sessions

Your data is saved locally on your device.

## Project Goal

The main goal of FocusForge is to make studying more organized and productive by bringing essential study management tools into one simple
