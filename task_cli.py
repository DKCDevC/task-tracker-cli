import sys
from task_service import TaskService, VALID_STATUSES
from storage import Storage

# ANSI Color Codes for premium terminal design (safe on all terminals that support ANSI)
COLOR_SUCCESS = "\033[92m"  # Bright Green
COLOR_ERROR = "\033[91m"    # Bright Red
COLOR_WARNING = "\033[93m"  # Bright Yellow
COLOR_CYAN = "\033[96m"     # Cyan
COLOR_RESET = "\033[0m"      # Reset colors
STYLE_DIM = "\033[2m"       # Faded text
STYLE_BOLD = "\033[1m"      # Bold text

def print_success(message: str):
    """Prints a styled green success message."""
    print(f"{COLOR_SUCCESS}{message}{COLOR_RESET}")

def print_error(message: str):
    """Prints a styled red error message."""
    # Print clean message as per specifications
    print(f"{COLOR_ERROR}{message}{COLOR_RESET}", file=sys.stderr)

def get_status_badge(status: str) -> str:
    """Returns a styled status badge based on its state."""
    if status == "todo":
        return f"{COLOR_WARNING}[TODO]{COLOR_RESET}"
    elif status == "in-progress":
        return f"{COLOR_CYAN}[IN-PROGRESS]{COLOR_RESET}"
    elif status == "done":
        return f"{COLOR_SUCCESS}[DONE]{COLOR_RESET}"
    return f"[{status}]"

def display_task(task):
    """
    Renders a single task in the requested output format.
    Matches the exact layout from specifications.
    """
    print(f"ID: {task.id}")
    print(f"Description: {task.description}")
    print(f"Status: {task.status}")
    print(f"Created At: {task.created_at}")
    print(f"Updated At: {task.updated_at}")
    print("-------------------------")

def display_help():
    """Prints a visually stunning and readable usage dashboard."""
    print(f"\n{COLOR_CYAN}{STYLE_BOLD}=== TASK TRACKER CLI ==={COLOR_RESET}")
    print(f"{STYLE_DIM}Build a clean, robust, and structured workflow.{COLOR_RESET}\n")
    print(f"{STYLE_BOLD}Usage:{COLOR_RESET}")
    print(f"  python task_cli.py <command> [arguments]\n")
    print(f"{STYLE_BOLD}Available Commands:{COLOR_RESET}")
    print(f"  {COLOR_CYAN}add{COLOR_RESET} <\"description\">           Add a new task (defaults to 'todo')")
    print(f"  {COLOR_CYAN}update{COLOR_RESET} <id> <\"description\">     Update the description of an existing task")
    print(f"  {COLOR_CYAN}delete{COLOR_RESET} <id>                    Delete a task by its ID")
    print(f"  {COLOR_CYAN}mark-in-progress{COLOR_RESET} <id>          Set a task's status to 'in-progress'")
    print(f"  {COLOR_CYAN}mark-done{COLOR_RESET} <id>                 Set a task's status to 'done'")
    print(f"  {COLOR_CYAN}list{COLOR_RESET}                           List all tracked tasks")
    print(f"  {COLOR_CYAN}list{COLOR_RESET} <status>                  List tasks filtered by: {COLOR_WARNING}todo{COLOR_RESET}, {COLOR_CYAN}in-progress{COLOR_RESET}, or {COLOR_SUCCESS}done{COLOR_RESET}")
    print(f"\n{STYLE_DIM}------------------------------------------------------------{COLOR_RESET}\n")

def main():
    service = TaskService()

    # Case 0: No arguments provided (Display interactive help)
    if len(sys.argv) < 2:
        display_help()
        sys.exit(0)

    command = sys.argv[1].strip().lower()

    # Case 1: ADD task
    if command == "add":
        if len(sys.argv) < 3:
            print_error("Missing description.")
            sys.exit(1)
        description = sys.argv[2]
        try:
            task = service.add_task(description)
            print_success(f"Task added successfully (ID: {task.id})")
        except ValueError as e:
            print_error(str(e))
            sys.exit(1)

    # Case 2: UPDATE task
    elif command == "update":
        if len(sys.argv) < 3:
            print_error("Invalid task ID.")
            sys.exit(1)
        if len(sys.argv) < 4:
            print_error("Missing description.")
            sys.exit(1)
            
        task_id_str = sys.argv[2]
        description = sys.argv[3]
        
        try:
            task_id = int(task_id_str)
        except ValueError:
            print_error("Invalid task ID.")
            sys.exit(1)
            
        try:
            service.update_task(task_id, description)
            print_success("Task updated successfully.")
        except ValueError as e:
            print_error(str(e))
            sys.exit(1)
        except KeyError as e:
            print_error("Task not found.")
            sys.exit(1)

    # Case 3: DELETE task
    elif command == "delete":
        if len(sys.argv) < 3:
            print_error("Invalid task ID.")
            sys.exit(1)
            
        task_id_str = sys.argv[2]
        try:
            task_id = int(task_id_str)
        except ValueError:
            print_error("Invalid task ID.")
            sys.exit(1)
            
        try:
            service.delete_task(task_id)
            print_success("Task deleted successfully.")
        except KeyError as e:
            print_error("Task not found.")
            sys.exit(1)

    # Case 4: MARK IN-PROGRESS
    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print_error("Invalid task ID.")
            sys.exit(1)
            
        task_id_str = sys.argv[2]
        try:
            task_id = int(task_id_str)
        except ValueError:
            print_error("Invalid task ID.")
            sys.exit(1)
            
        try:
            service.mark_in_progress(task_id)
            print_success("Task updated successfully.")
        except KeyError as e:
            print_error("Task not found.")
            sys.exit(1)

    # Case 5: MARK DONE
    elif command == "mark-done":
        if len(sys.argv) < 3:
            print_error("Invalid task ID.")
            sys.exit(1)
            
        task_id_str = sys.argv[2]
        try:
            task_id = int(task_id_str)
        except ValueError:
            print_error("Invalid task ID.")
            sys.exit(1)
            
        try:
            service.mark_done(task_id)
            print_success("Task updated successfully.")
        except KeyError as e:
            print_error("Task not found.")
            sys.exit(1)

    # Case 6: LIST tasks
    elif command == "list":
        status = None
        if len(sys.argv) >= 3:
            status = sys.argv[2].strip().lower()
            if status not in VALID_STATUSES:
                print_error("Invalid status.")
                sys.exit(1)
        
        try:
            tasks = service.list_tasks(status)
        except ValueError as e:
            print_error(str(e))
            sys.exit(1)
            
        if not tasks:
            if status:
                print(f"No tasks found with status '{status}'.")
            else:
                print("No tasks found.")
            sys.exit(0)
            
        for task in tasks:
            display_task(task)

    # Case 7: Invalid Command
    else:
        print_error("Invalid command.")
        sys.exit(1)

if __name__ == "__main__":
    main()
