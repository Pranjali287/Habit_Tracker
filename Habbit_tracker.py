from datetime import datetime
class HabitTracker:
    def __init__(self):
        # We'll keep habits in a dictionary
        # Example: {"exercise": ["2025-09-24", "2025-09-25"]}
        self.habits = {}

    def add_habit(self):
        habit = input("Enter a new habit you'd like to track: ").strip().lower()
        
        if not habit:
            print(" You didn’t type anything. Try again.")
            return
        
        if habit in self.habits:
            print(f"ℹ The habit '{habit}' is already on your list.")
        else:
            self.habits[habit] = []
            print(f" Nice! '{habit}' has been added to your habits.")

    def mark_habit(self):
        habit = input(" Which habit did you complete today? ").strip().lower()
        
        if not habit:
            print(" You didn’t type anything. Try again.")
            return
        
        if habit not in self.habits:
            print(f" Hmm... '{habit}' isn’t on your list yet. Add it first.")
            return
        
        today = datetime.now().strftime("%Y-%m-%d")
        if today in self.habits[habit]:
            print(f"✔️ You already marked '{habit}' as done today. Great consistency!")
        else:
            self.habits[habit].append(today)
            print(f"🎉 Awesome job! '{habit}' marked as completed for {today}.")

    def show_habits(self):
        if not self.habits:
            print(" You don’t have any habits yet. Add one to get started!")
            return
        
        print("\n Your Habits:")
        for habit, dates in self.habits.items():
            print(f" {habit.capitalize()}")
            if dates:
                print(f" Done on: {', '.join(dates)}")
            else:
                print(" Not done yet.")
        print("-" * 40)


def main():
    tracker = HabitTracker()
    print(" Welcome to your Habit Tracker! Let’s build some great habits together. ")

    while True:
        print("\n--- Main Menu ---")
        print("1️ Add a new habit")
        print("2️ Mark a habit as done today")
        print("3️ Show all habits")
        print("4️ Exit")
        
        choice = input(" Choose an option (1-4): ").strip()

        if choice == "1":
            tracker.add_habit()
        elif choice == "2":
            tracker.mark_habit()
        elif choice == "3":
            tracker.show_habits()
        elif choice == "4":
            print(" Goodbye! Keep showing up for yourself every day. You got this! ")
            break
        else:
            print("That’s not a valid choice. Please pick 1, 2, 3, or 4.")

main()
