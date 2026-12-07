# Weekly Study Time Tracker

A menu-driven Python capstone project to record and analyse a student's study time over one week.

## Features
1. Add a study session (day, subject, and minutes).
2. View all saved study sessions.
3. Show a weekly summary with total time, average session length, subject-wise totals, and day-wise totals.
4. Display charts for study time by day and by subject.
5. Exit the application.

## Requirements
- Python 3.8 or newer
- Matplotlib (required only for charts)

## How to Run
1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run:
   `python main.py`

The application creates `data/study_sessions.csv` automatically. On the first run, it inserts 12 sample sessions across four subjects and all seven days. New sessions are saved in the CSV file and remain available after the program closes.

## Menu
```text
1. Add a Study Session
2. View Saved Sessions
3. Show Weekly Summary
4. Display Charts
5. Exit
```

## Data Format
- `day`: integer from 1 to 7 (1 = Monday, 7 = Sunday)
- `subject`: subject name
- `minutes`: positive whole number

## Project Structure
```text
Weekly-Study-Time-Tracker/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    └── study_sessions.csv
```

## Python Concepts Used
- Variables and data types
- Dictionaries and lists
- Loops and conditional statements
- Functions and modular programming
- Exception handling and input validation
- CSV file handling
- Data aggregation with `collections.defaultdict`
- Data visualisation with Matplotlib
