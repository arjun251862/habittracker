import json
import os

FILE = "habits.json"

def load_habits():
    if not os.path.exists(FILE):
        return []

    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_habits(habits):
    with open(FILE, "w") as f:
        json.dump(habits, f, indent=2)

def add_habit(name):
    habits = load_habits()

    habits.append({
        "name": name,
        "streak": 0
    })

    save_habits(habits)
    print("Habit added.")

def view_habits():
    habits = load_habits()

    if not habits:
        print("No habits found.")
        return

    print("\nYour Habits:\n")

    for i, habit in enumerate(habits, start=1):
        print(f"{i}. {habit['name']} | Streak: {habit['streak']}")

def complete_habit(index):
    habits = load_habits()

    if 0 < index <= len(habits):
        habits[index - 1]["streak"] += 1
        save_habits(habits)
        print("Habit completed for today.")
    else:
        print("Invalid habit number.")

def delete_habit(index):
    habits = load_habits()

    if 0 < index <= len(habits):
        removed = habits.pop(index - 1)
        save_habits(habits)
        print(f'Deleted: {removed["name"]}')
    else:
        print("Invalid habit number.")

def main():
    while True:
        print("\n===== HABIT TRACKER =====")
        print("1. View Habits")
        print("2. Add Habit")
        print("3. Complete Habit")
        print("4. Delete Habit")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            view_habits()

        elif choice == "2":
            name = input("Enter habit name: ").strip()

            if name:
                add_habit(name)
            else:
                print("Habit name cannot be empty.")

        elif choice == "3":
            view_habits()

            try:
                idx = int(input("Enter habit number: "))
                complete_habit(idx)
            except ValueError:
                print("Enter a valid number.")

        elif choice == "4":
            view_habits()

            try:
                idx = int(input("Enter habit number to delete: "))
                delete_habit(idx)
            except ValueError:
                print("Enter a valid number.")

        elif choice == "5":
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()