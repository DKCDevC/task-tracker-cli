import datetime
from task import Task
from storage import Storage

# Centralized status configuration
VALID_STATUSES = {"todo", "in-progress", "done"}

class TaskService:
    """
    Business Logic Layer orchestrating CLI requests and storage updates.
    Ensures correct ID assignment, status validation, and data mappings.
    """
    def __init__(self, storage: Storage = None):
        self.storage = storage if storage else Storage()

    def _load_task_objects(self) -> list[Task]:
        """Utility method to load tasks and deserialize them into Task objects."""
        raw_data = self.storage.load_tasks()
        return [Task.from_dict(item) for item in raw_data]

    def _save_task_objects(self, tasks: list[Task]):
        """Utility method to serialize Task objects and write them to storage."""
        raw_data = [task.to_dict() for task in tasks]
        self.storage.save_tasks(raw_data)

    def add_task(self, description: str) -> Task:
        """
        Creates a new task.
        Validates the description and auto-increments the ID using max(id) + 1.
        """
        if not description or not description.strip():
            raise ValueError("Description cannot be empty.")

        tasks = self._load_task_objects()
        
        # ID Auto-Increment Logic: max(id) + 1
        new_id = max([task.id for task in tasks]) + 1 if tasks else 1
        
        new_task = Task(task_id=new_id, description=description.strip())
        tasks.append(new_task)
        self._save_task_objects(tasks)
        
        return new_task

    def update_task(self, task_id: int, description: str) -> Task:
        """
        Updates the description of an existing task.
        Updates the 'updated_at' timestamp.
        """
        if not description or not description.strip():
            raise ValueError("Description cannot be empty.")

        tasks = self._load_task_objects()
        
        # Search for task by ID
        target_task = None
        for task in tasks:
            if task.id == task_id:
                target_task = task
                break
        
        if not target_task:
            raise KeyError("Task not found.")

        target_task.description = description.strip()
        target_task.updated_at = datetime.datetime.now().isoformat(timespec='seconds')
        
        self._save_task_objects(tasks)
        return target_task

    def delete_task(self, task_id: int):
        """
        Deletes a task by ID from the task storage.
        """
        tasks = self._load_task_objects()
        
        # Check if task exists first
        task_exists = any(task.id == task_id for task in tasks)
        if not task_exists:
            raise KeyError("Task not found.")

        # Filter out the task
        tasks = [task for task in tasks if task.id != task_id]
        self._save_task_objects(tasks)

    def _update_status(self, task_id: int, status: str) -> Task:
        """Helper method to transition a task's status."""
        if status not in VALID_STATUSES:
            raise ValueError("Invalid status.")

        tasks = self._load_task_objects()
        
        target_task = None
        for task in tasks:
            if task.id == task_id:
                target_task = task
                break
        
        if not target_task:
            raise KeyError("Task not found.")

        target_task.status = status
        target_task.updated_at = datetime.datetime.now().isoformat(timespec='seconds')
        
        self._save_task_objects(tasks)
        return target_task

    def mark_in_progress(self, task_id: int) -> Task:
        """Marks task status as in-progress."""
        return self._update_status(task_id, "in-progress")

    def mark_done(self, task_id: int) -> Task:
        """Marks task status as done."""
        return self._update_status(task_id, "done")

    def list_tasks(self, status: str = None) -> list[Task]:
        """
        Retrieves all tasks or filters by a valid status.
        Raises ValueError if an invalid status is requested.
        """
        tasks = self._load_task_objects()
        
        if status is not None:
            if status not in VALID_STATUSES:
                raise ValueError("Invalid status.")
            tasks = [task for task in tasks if task.status == status]
            
        return tasks
