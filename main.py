"""
Weekly Study Time Tracker
A menu-driven Python application for recording and analysing one week's study time.
Run: python main.py
"""
import csv
import os
from collections import defaultdict

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "study_sessions.csv")
DAYS = {
    1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday",
    5: "Friday", 6: "Saturday", 7: "Sunday"
}
FIELDS = ["day", "subject", "minutes"]


def ensure_data_file():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def seed_sample_data():
    ensure_data_file()
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        if list(csv.DictReader(file)):
            return
    samples = [
        {"day": 1, "subject": "Python", "minutes": 45},
        {"day": 1, "subject": "Mathematics", "minutes": 30},
        {"day": 2, "subject": "Physics", "minutes": 50},
        {"day": 2, "subject": "Python", "minutes": 40},
        {"day": 3, "subject": "Mathematics", "minutes": 60},
        {"day": 3, "subject": "Web Development", "minutes": 45},
        {"day": 4, "subject": "Physics", "minutes": 35},
        {"day": 4, "subject": "Python", "minutes": 55},
        {"day": 5, "subject": "Mathematics", "minutes": 40},
        {"day": 5, "subject": "Web Development", "minutes": 50},
        {"day": 6, "subject": "Python", "minutes": 60},
        {"day": 7, "subject": "Physics", "minutes": 30},
    ]
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        csv.DictWriter(file, fieldnames=FIELDS).writerows(samples)


def load_sessions():
    ensure_data_file()
    sessions = []
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                day, minutes = int(row["day"]), int(row["minutes"])
                subject = row["subject"].strip()
                if day in DAYS and minutes > 0 and subject:
                    sessions.append({"day": day, "subject": subject, "minutes": minutes})
            except (ValueError, KeyError):
                continue
    return sessions


def save_session(day, subject, minutes):
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        csv.DictWriter(file, fieldnames=FIELDS).writerow(
            {"day": day, "subject": subject, "minutes": minutes}
        )


def add_session():
    print("\n--- Add Study Session ---")
    try:
        day = int(input("Enter day (1=Monday ... 7=Sunday): ").strip())
        if day not in DAYS:
            print("Invalid day. Enter a number from 1 to 7.")
            return
        subject = input("Enter subject name: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return
        minutes = int(input("Enter minutes studied: ").strip())
        if minutes <= 0:
            print("Minutes must be a positive whole number.")
            return
        save_session(day, subject, minutes)
        print(f"Saved: {DAYS[day]} | {subject} | {minutes} minutes")
    except ValueError:
        print("Invalid input. Day and minutes must be whole numbers.")


def view_sessions():
    print("\n--- Saved Study Sessions ---")
    sessions = load_sessions()
    if not sessions:
        print("No sessions found.")
        return
    print(f"{'No.':<5}{'Day':<14}{'Subject':<24}{'Minutes':>10}")
    print("-" * 53)
    for number, item in enumerate(sessions, 1):
        print(f"{number:<5}{DAYS[item['day']]:<14}{item['subject']:<24}{item['minutes']:>10}")
    print("-" * 53)
    print(f"Total sessions: {len(sessions)}")


def show_summary():
    print("\n--- Weekly Study Summary ---")
    sessions = load_sessions()
    if not sessions:
        print("No sessions available.")
        return
    subject_totals, day_totals = defaultdict(int), defaultdict(int)
    for item in sessions:
        subject_totals[item["subject"]] += item["minutes"]
        day_totals[item["day"]] += item["minutes"]
    total = sum(item["minutes"] for item in sessions)
    print(f"Total study time: {total} minutes ({total / 60:.2f} hours)")
    print(f"Total sessions: {len(sessions)}")
    print(f"Average per session: {total / len(sessions):.1f} minutes")
    print("\nSubject-wise study time:")
    for subject, minutes in sorted(subject_totals.items(), key=lambda pair: pair[1], reverse=True):
        print(f"  {subject:<22} {minutes:>4} minutes")
    print("\nDay-wise study time:")
    for day, name in DAYS.items():
        print(f"  {name:<12} {day_totals[day]:>4} minutes")


def display_charts():
    print("\n--- Study Time Charts ---")
    sessions = load_sessions()
    if not sessions:
        print("No sessions available to plot.")
        return
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is missing. Run: pip install -r requirements.txt")
        return
    day_totals, subject_totals = {day: 0 for day in DAYS}, defaultdict(int)
    for item in sessions:
        day_totals[item["day"]] += item["minutes"]
        subject_totals[item["subject"]] += item["minutes"]
    plt.figure(figsize=(9, 5))
    plt.bar([DAYS[d] for d in DAYS], [day_totals[d] for d in DAYS])
    plt.title("Weekly Study Time by Day")
    plt.xlabel("Day")
    plt.ylabel("Minutes Studied")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.show()
    plt.figure(figsize=(8, 5))
    plt.bar(list(subject_totals), list(subject_totals.values()))
    plt.title("Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Minutes Studied")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.show()


def show_menu():
    print("\n" + "=" * 42)
    print("       WEEKLY STUDY TIME TRACKER")
    print("=" * 42)
    print("1. Add a Study Session")
    print("2. View Saved Sessions")
    print("3. Show Weekly Summary")
    print("4. Display Charts")
    print("5. Exit")
    print("=" * 42)


def main():
    ensure_data_file()
    seed_sample_data()
    print("Welcome! Sessions are stored in data/study_sessions.csv.")
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Select an option from 1 to 5.")


if __name__ == "__main__":
    main()
