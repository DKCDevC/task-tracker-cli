import datetime

class Task:
    """
    Represents a single Task in the tracker system.
    Encapsulates internal snake_case fields and maps them to external camelCase JSON fields.
    """
    def __init__(self, task_id, description, status="todo", created_at=None, updated_at=None):
        self.id = int(task_id)
        self.description = str(description)
        self.status = str(status)
        
        # Set default timestamps if not provided (i.e. when creating a new task)
        now_str = datetime.datetime.now().isoformat(timespec='seconds')
        self.created_at = created_at if created_at else now_str
        self.updated_at = updated_at if updated_at else now_str

    def to_dict(self):
        """Converts the Task object to a dictionary matching the external JSON spec."""
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at
        }

    @classmethod
    def from_dict(cls, data):
        """Creates a Task instance from a dictionary containing external JSON spec fields."""
        return cls(
            task_id=data["id"],
            description=data["description"],
            status=data["status"],
            created_at=data["createdAt"],
            updated_at=data["updatedAt"]
        )

    def __str__(self):
        return (
            f"ID: {self.id}\n"
            f"Description: {self.description}\n"
            f"Status: {self.status}\n"
            f"Created At: {self.created_at}\n"
            f"Updated At: {self.updated_at}"
        )
