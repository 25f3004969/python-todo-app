import json
from pathlib import Path

FILE_NAME = Path(__file__).with_name("tasks.json")


# Load tasks from JSON file
def load_tasks():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            tasks = json.load(file)
            if not isinstance(tasks, list) or not all(
                isinstance(item, str) for item in tasks
            ):
                raise ValueError("Invalid task data")
            return tasks
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, ValueError):
        print("Invalid tasks.json file. Starting with an empty list.")
        return []


# Save tasks to JSON file
def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def task():
    tasks = load_tasks()

    print("Welcome to the To-Do App!")

    if tasks:
        print("\nYour saved tasks:")
        for index, item in enumerate(tasks, start=1):
            print(f"{index}. {item}")
    else:
        print("No saved tasks found.")

    while True:
        print("\n1-Add task")
        print("2-Update task")
        print("3-Remove task")
        print("4-View tasks")
        print("5-Exit")

        try:
            operation = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if operation == 1:
            new_task = input("Enter the task you want to add: ")

            tasks.append(new_task)
            save_tasks(tasks)

            print(f"Task '{new_task}' added successfully!")

        elif operation == 2:
            try:
                updated_value = int(
                    input("Enter the task number you want to update: ")
                )
            except ValueError:
                print("Please enter a valid task number!")
                continue

            if 1 <= updated_value <= len(tasks):
                updated_task = input("Enter the updated task: ")

                tasks[updated_value - 1] = updated_task
                save_tasks(tasks)

                print("Task updated successfully!")
            else:
                print("Invalid task number!")

        elif operation == 3:
            remove_task = input("Enter the task you want to remove: ")

            if remove_task in tasks:
                tasks.remove(remove_task)
                save_tasks(tasks)

                print(f"Task '{remove_task}' removed successfully!")
            else:
                print(f"Task '{remove_task}' not found!")

        elif operation == 4:
            if tasks:
                print("\nToday's Tasks:")
                for index, item in enumerate(tasks, start=1):
                    print(f"{index}. {item}")
            else:
                print("No tasks available!")

        elif operation == 5:
            print("Exiting the To-Do App. Goodbye!")
            break

        else:
            print("Invalid operation. Please try again.")


if __name__ == "__main__":
    task()