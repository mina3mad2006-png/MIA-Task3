import json
import os

# Name of the file where we save the tasks so they don't get lost when the program closes
save_file = "mcqueen_tasks.json"

# Load existing tasks from the file if it exists
if os.path.exists(save_file):
    # The file already exists, so we open it and load whatever tasks were saved before
    with open(save_file, "r", encoding="utf-8") as file:
        race_tasks = json.load(file)
else:
    # First time running the program, so we just start with an empty list
    race_tasks = []

print("LIGHTNING MCQUEEN'S TO-DO LIST")
print("Gotta get ready for the big race! Here's what's on deck:")

# Main loop: keeps showing the menu until the user chooses to quit
while True:
    print("\n1. Add a task")
    print("2. View my to-do list")
    print("3. Mark a task as done")
    print("4. Remove a task")
    print("5. Quit")
    choice = input("\nWhat's the move, champ? ").strip()

    if choice == "1":
        # Add a new task
        task_text = input("What's the task, champ? ").strip()
        # Each task is a dictionary with the task text and a "done" flag (starts as False)
        race_tasks.append({"task": task_text, "done": False})
        print(f'Got it! "{task_text}" added to your list.')

    elif choice == "2":
        # View all tasks
        if not race_tasks:
            # Friendly message so an empty list doesn't look broken
            print("Your list is empty. Kachow, nothing to do!")
        # enumerate(race_tasks, 1) gives us a number starting at 1 for each task
        for index, task in enumerate(race_tasks, 1):
            status = "DONE" if task["done"] else "PENDING"
            print(f'{index}. [{status}] {task["task"]}')

    elif choice == "3":
        # Mark a task as done
        task_number = int(input("Which task number is done? "))
        # Subtract 1 because lists start at index 0, but we show tasks starting at 1
        race_tasks[task_number - 1]["done"] = True
        print("Nice! Task checked off.")

    elif choice == "4":
        # Remove a task from the list
        task_number = int(input("Which task number to remove? "))
        # .pop() removes the task at that index and gives it back to us
        removed_task = race_tasks.pop(task_number - 1)
        print(f'Removed "{removed_task["task"]}" from your list.')

    elif choice == "5":
        # Exit the program
        print("Ka-chow! See you at the finish line. Goodbye!")
        break

    else:
        # Handles any input that isn't 1-5
        print("That's not on the menu, champ. Try again.")

    # Save the tasks to the file after each operation.
    # This runs every time the loop finishes (except when we broke out with "5"),
    # so the file always reflects the latest state of the list.
    with open(save_file, "w", encoding="utf-8") as file:
        json.dump(race_tasks, file, indent=2, ensure_ascii=False)