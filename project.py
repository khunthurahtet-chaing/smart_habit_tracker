import json
from datetime import date

DATA_FILE = "habits.json"


class HabitTracker:
    def __init__(self):
        self.habits = self.load()

    def load(self):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return {}

    def save(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.habits, file, indent=4)

    def add_habit(self, name):
        if name in self.habits:
            print("Habit already exists.")
            return
        self.habits[name] = []
        self.save()
        print(f"Added habit: {name}")

    def log(self, name):
        if name not in self.habits:
            print("Habit not found.")
            return
        today = str(date.today())
        if today in self.habits[name]:
            print("Already logged today.")
            return
        self.habits[name].append(today)
        self.save()
        print(f"Logged {name} for today.")

    def show(self):
        if not self.habits:
            print("No habits yet.")
            return

        print("\nYour Habits:")
        for habit, logs in self.habits.items():
            print(f"- {habit}: {len(logs)} days logged")

    def report(self, name):
        if name not in self.habits:
            print("Habit not found.")
            return

        logs = self.habits[name]
        print(f"\nReport for '{name}':")
        print(f"Total days: {len(logs)}")
        print("Logged on:")
        for day in logs:
            print(f"  • {day}")


def menu():
    tracker = HabitTracker()

    while True:
        print("\n=== Habit Tracker ===")
        print("1. Add habit")
        print("2. Log habit for today")
        print("3. Show all habits")
        print("4. Habit report")
        print("5. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            tracker.add_habit(input("Habit name: "))
        elif choice == "2":
            tracker.log(input("Habit name: "))
        elif choice == "3":
            tracker.show()
        elif choice == "4":
            tracker.report(input("Habit name: "))
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
