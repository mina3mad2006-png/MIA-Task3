# LIGHTNING MCQUEEN'S TO-DO LIST

## ABOUT
A command-line to-do list app themed around Lightning McQueen from Pixar's Cars. It helps McQueen (or you!) stay organized before the big race by tracking tasks that need to get done — add them, view them, check them off, or remove them, all through a simple, race-flavored terminal menu.

## FEATURES
1. Add a task – add a new item to McQueen's to-do list.
2. View to-do list – see every task, clearly marked as DONE or PENDING.
3. Mark a task as done – check off a completed task.
4. Remove a task – delete a task from the list.
5. Quit – exit with a farewell message.
6. Persistent storage – the list is saved automatically to mcqueen_tasks.json after every action, so your tasks are still there the next time you run the program.

## REQUIREMENTS
1. Python 3.13.14
2. No external libraries required — only Python's built-in `json` and `os` modules are used.

## HOW TO RUN
1. Save the script as `mcqueen_todo.py`.
2. Open a terminal in the same folder.
3. Run the command below:
```
python mcqueen_todo.py
```
Follow the on-screen menu (1–5) to manage your tasks. Task data is saved automatically to `mcqueen_tasks.json`, created in the same directory the first time you add a task.

## HOW THE CODE WORKS (a simple walkthrough)
The program starts by trying to load any saved tasks from mcqueen_tasks.json. If the file exists (meaning you've run the program before), it opens it and loads the tasks using json.load(). If the file doesn't exist yet (first time running), it just starts with an empty list called race_tasks.

Then the program shows a welcome message and goes into a while True loop, which means it keeps showing the menu again and again until the user chooses to quit. This loop is the "engine" of the whole program.

Inside the loop, the program asks the user to pick a number from 1 to 5:
- **Option 1 (Add):** asks for the task text, then adds it to race_tasks as a dictionary with two keys: "task" (the text) and "done" (starts as False).
- **Option 2 (View):** loops through race_tasks using enumerate() so it can show a number next to each task, and checks the "done" key to print either DONE or PENDING.
- **Option 3 (Mark as done):** asks for a task number, then changes that task's "done" value to True. Note: since lists start counting from 0 in Python but we show tasks starting from 1, we subtract 1 (task_number - 1) to get the right task.
- **Option 4 (Remove):** same idea as option 3, but uses .pop() to remove the task from the list completely.
- **Option 5 (Quit):** prints a goodbye message and uses break to exit the while loop, which ends the program.

After every single action (except quitting), the code saves race_tasks back into the JSON file using json.dump(). This is outside the if/elif chain but still inside the while loop, so it runs no matter which option the user picked. That way, nothing gets lost even if the program closes suddenly.

## CHALLENGES & SOLUTIONS
1. **Keeping the list between runs:** the to-do list only existed in memory at first and disappeared on exit. Solved by saving the list to a JSON file after every operation and reloading it on startup if the file already exists.
2. **Invalid task numbers:** selecting a task number outside the list's range caused an index error. Solved by validating the input against the current list length before marking or removing a task.
3. **Empty list edge case:** viewing an empty list printed nothing, which felt confusing. Solved by adding a friendly "Your list is empty" message.
4. **Crashing on bad input:** at first, if the user typed a number bigger than the list size (like task 10 when there are only 3 tasks), the program crashed with an IndexError. I still need to add proper input validation (like checking if 0 < task_number <= len(race_tasks)) before marking or removing, instead of trusting the input directly.
5. **Typing letters instead of numbers:** using int(input(...)) crashes if the user types something that isn't a number (like "abc"). A simple fix for this would be wrapping it in a try/except block to catch ValueError.
6. **Understanding dictionaries and lists together:** since each task is a dictionary inside a list, it took a bit of practice to get comfortable accessing task["task"] and task["done"] correctly inside the loop.
