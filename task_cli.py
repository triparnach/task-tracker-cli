import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

TASKS_FILE = Path("tasks.json")


def load_tasks():
    """Load tasks, or start with an empty list if the file doesn't exist."""
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError("tasks.json contains invalid JSON.") from error

    if not isinstance(tasks, list):
        raise ValueError("tasks.json must contain a list of tasks.")

    return tasks


def save_tasks(tasks):
    """Write the task list to the JSON file."""
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)


def add_task(description):
    description = description.strip()
    if not description:
        raise ValueError("Task description cannot be empty.")

    tasks = load_tasks()
    task_id = max((task.get("id", 0) for task in tasks), default=0) + 1
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")

    task = {
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": timestamp,
        "updatedAt": timestamp,
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {task_id})")


def list_tasks(status=None):
    """Print all tasks, or only tasks matching a status."""
    tasks = load_tasks()

    if status is not None:
        tasks = [task for task in tasks if task["status"] == status]

    if not tasks:
        if status is None:
            print("No tasks found.")
        else:
            print(f"No {status} tasks found.")
        return

    print(f"{'ID':<4} {'STATUS':<12} DESCRIPTION")
    print("-" * 50)

    for task in tasks:
        print(f"{task['id']:<4} {task['status']:<12} {task['description']}")


def set_task_status(task_id, status):
    """Change a task's status and record when it changed."""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = datetime.now(timezone.utc).isoformat(
                timespec="seconds"
            )
            save_tasks(tasks)
            print(f"Task {task_id} marked as {status}.")
            return

    raise ValueError(f"No task found with ID {task_id}.")


def update_task(task_id, description):
    """Change a task's description and record when it changed."""
    description = description.strip()
    if not description:
        raise ValueError("Task description cannot be empty.")

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            task["updatedAt"] = datetime.now(timezone.utc).isoformat(
                timespec="seconds"
            )
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully.")
            return

    raise ValueError(f"No task found with ID {task_id}.")

def delete_task(task_id):
    """Remove a task by its ID."""
    tasks = load_tasks()
    remaining_tasks = [task for task in tasks if task["id"] != task_id]

    if len(remaining_tasks) == len(tasks):
        raise ValueError(f"No task found with ID {task_id}.")

    save_tasks(remaining_tasks)
    print(f"Task {task_id} deleted successfully.")


def main():
    parser = argparse.ArgumentParser(description="Track tasks from the command line.")
    commands = parser.add_subparsers(dest="command", required=True)

    add_command = commands.add_parser("add", help="Add a new task")
    add_command.add_argument("description", help="What you need to do")

    list_command = commands.add_parser("list", help="List tasks")
    list_command.add_argument(
        "status",
        nargs="?",
        choices=["todo", "in-progress", "done"],
        help="Optional status filter",
    )

    in_progress_command = commands.add_parser(
        "mark-in-progress", help="Mark a task as in progress"
    )
    in_progress_command.add_argument("task_id", type=int, help="The task ID")

    done_command = commands.add_parser("mark-done", help="Mark a task as done")
    done_command.add_argument("task_id", type=int, help="The task ID")

    update_command = commands.add_parser("update", help="Update a task description")
    update_command.add_argument("task_id", type=int, help="The task ID")
    update_command.add_argument("description", help="The task's new description")
    delete_command = commands.add_parser("delete", help="Delete a task")
    delete_command.add_argument("task_id", type=int, help="The task ID")

    args = parser.parse_args()

    try:
        if args.command == "add":
            add_task(args.description)
        elif args.command == "list":
            list_tasks(args.status)
        elif args.command == "mark-in-progress":
            set_task_status(args.task_id, "in-progress")
        elif args.command == "mark-done":
            set_task_status(args.task_id, "done")
        elif args.command == "update":
            update_task(args.task_id, args.description)
        elif args.command == "delete":
            delete_task(args.task_id)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
