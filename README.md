# Task Tracker CLI

A command-line task manager built with Python's standard library. Add, update, delete, and track tasks from PowerShell.

## Features

- Add tasks with unique IDs
- Update descriptions
- Mark tasks as `todo`, `in-progress`, or `done`
- List all tasks or filter by status
- Delete tasks by ID
- Save tasks with creation and update timestamps

## Requirements

- Python 3.11 or newer
- No external packages

## Usage

Run commands from this project folder.

Add a task:

```powershell
python task_cli.py add "Buy groceries"
```

List all tasks:

```powershell
python task_cli.py list
```

Update task `1`:

```powershell
python task_cli.py update 1 "Buy groceries and cook dinner"
```

Change task status:

```powershell
python task_cli.py mark-in-progress 1
python task_cli.py mark-done 1
```

List tasks by status:

```powershell
python task_cli.py list todo
python task_cli.py list in-progress
python task_cli.py list done
```

Delete task `1`:

```powershell
python task_cli.py delete 1
```

The first task command creates `tasks.json` in this folder. Each task stores an ID, description, status, creation time, and last update time.

## Roadmap project

Built for the [roadmap.sh Task Tracker project](https://roadmap.sh/projects/task-tracker).

