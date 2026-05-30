# Task Tracker CLI

A lightweight, production-ready Command Line Interface (CLI) application built using pure **Python** to track and manage your daily tasks. 

This project follows strict Object-Oriented Programming (OOP) and layered software engineering principles using **only the Python standard library**.

---

## Features

- **No External Dependencies**: Pure Python using standard modules like `sys`, `json`, `os`, and `datetime`.
- **Three-Tier Architecture**: Clean separations of concerns: UI/CLI → Service/Business Logic → JSON File Storage.
- **Pythonic Internals & Standard JSON API**: Uses snake_case (`created_at`, `updated_at`) internally and serializes to camelCase (`createdAt`, `updatedAt`) for the JSON output.
- **Auto-Incrementing Tasks**: Uses `max(id) + 1` logic to safeguard ID uniqueness even after deletions.
- **Self-Healing Storage**: Robust JSON storage that handles corrupted files, non-list schemas, and empty contents elegantly.
- **Detailed Error Handling**: Clean outputs for missing args, invalid IDs, unknown commands, and empty inputs.
- **Visually Polished Terminal Design**: Colorized success, warning, and error outputs with ANSI colors.

---

## Project Structure

```txt
task-tracker/
│── task_cli.py       # Command Line Interface & sys.argv parsing
│── task_service.py   # Business operations and state management
│── task.py           # Task domain model with dict mappings
│── storage.py        # File handler supporting JSON reading, writing, and self-healing
│── tasks.json        # Auto-created persistence file
└── README.md         # Documentation
```

---

## Installation

No installations or virtual environments required! Just clone or copy the project files to a folder and verify you have Python 3.8+ installed:

```bash
python --version
```

---

## Usage

Run the entry point `task_cli.py` with positional arguments from your terminal:

```bash
python task_cli.py <command> [arguments]
```

To display a stunning, colorized help page, simply run without any arguments:
```bash
python task_cli.py
```

---

## Example Commands

### 1. Add a Task
Adds a task. Tasks are created with a default status of `todo`.
```bash
python task_cli.py add "Buy groceries"
```

### 2. Update a Task
Updates the description of an existing task by its ID and refreshes its `updatedAt` timestamp.
```bash
python task_cli.py update 1 "Buy groceries and cook dinner"
```

### 3. Mark a Task as In-Progress
Changes a task's status to `in-progress`.
```bash
python task_cli.py mark-in-progress 1
```

### 4. Mark a Task as Done
Changes a task's status to `done`.
```bash
python task_cli.py mark-done 1
```

### 5. Delete a Task
Removes a task by its ID.
```bash
python task_cli.py delete 1
```

### 6. List Tasks
List all tasks currently tracked:
```bash
python task_cli.py list
```

List only tasks matching a specific status:
```bash
python task_cli.py list todo
python task_cli.py list in-progress
python task_cli.py list done
```

---

## Example Output

### Task Added Successfully
```txt
✓ Task added successfully (ID: 1)
```

### Task Listing
```txt
ID: 1
Description: Buy groceries and cook dinner
Status: in-progress
Created At: 2026-05-30T10:30:00
Updated At: 2026-05-30T10:35:12
-------------------------
```

---

## Error Handling

All edge cases are intercepted and handled with user-friendly error codes and messages without throwing unhandled exceptions to the console:

| Trigger Scenario | Execution Command | Output Result |
| :--- | :--- | :--- |
| **Missing Command Parameters** | `python task_cli.py add` | `✗ Error: Missing description.` |
| **Empty Inputs** | `python task_cli.py add ""` | `✗ Error: Description cannot be empty.` |
| **Non-Integer IDs** | `python task_cli.py delete abc` | `✗ Error: Invalid task ID.` |
| **Task Not Found** | `python task_cli.py mark-done 99` | `✗ Error: Task not found.` |
| **Invalid Listing Filter** | `python task_cli.py list archived` | `✗ Error: Invalid status.` |
| **Invalid Commands** | `python task_cli.py archive 1` | `✗ Error: Invalid command.` |

---

## Design Decisions

### 1. Separation of Concerns (SoC)
The application maintains a strict linear layout:
```
CLI ──> Service ──> Storage ──> tasks.json
```
- The **CLI layer** handles all terminal input validation, exit codes, and output color formatting.
- The **Service layer** governs the task business logic, validation rules, ID calculation, and timestamps.
- The **Storage layer** handles low-level details (such as reading, writing, parsing, and recovery checks) without being aware of domain logic.

### 2. CamelCase mapping for external JSON keys
In Python, standard style guidelines suggest snake_case (`created_at`, `updated_at`). However, APIs and system integrations typically expect camelCase (`createdAt`, `updatedAt`). The domain `Task` model has dedicated methods (`to_dict` and `from_dict`) that translate internal snake_case variables to standard camelCase properties seamlessly, ensuring the codebase is both idiomatic and compliant with external specs.

### 3. Self-Healing and Non-Crashing Storage
JSON files can get corrupted (such as half-written files, empty contents, or manually modified invalid objects). Rather than crashing with tracebacks, our `Storage` loader handles missing files, empty files, non-list elements (e.g. `{}` instead of `[]`), and `JSONDecodeErrors` gracefully, reverting to a clean list structure automatically and logging a subtle warning to `stderr`.

### 4. Robust ID Increment Logic
Deleting items in trackers creates ID gaps. Relying on `len(tasks) + 1` causes duplicate IDs. Calculating the new task ID using `max(task.id for task in tasks) + 1` guarantees that every new task has a unique and incremental key.
