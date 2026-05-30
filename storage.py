import os
import json
import sys

class Storage:
    """
    Handles read/write operations on the tasks JSON file.
    Includes robust recovery features for empty, missing, corrupted, or malformed JSON storage files.
    """
    def __init__(self, filepath="tasks.json"):
        self.filepath = filepath

    def load_tasks(self) -> list:
        """
        Loads tasks list from the JSON file.
        Recovers gracefully if the file does not exist, is empty, corrupted, or does not contain a list.
        """
        # Case 1: File does not exist
        if not os.path.exists(self.filepath):
            self.save_tasks([])
            return []

        # Case 2: File exists but is empty or contains only whitespace
        try:
            if os.path.getsize(self.filepath) == 0:
                return []
        except OSError:
            pass

        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return []
                
                data = json.loads(content)
                
                # Case 3: Parsed data is not a list
                if not isinstance(data, list):
                    # We fallback to returning an empty list
                    return []
                
                return data

        # Case 4: JSON is corrupted
        except json.JSONDecodeError:
            print("Warning: Corrupted tasks.json detected. Starting with empty task list.", file=sys.stderr)
            return []
        except Exception as e:
            # Catch-all for other disk/permission errors
            print(f"Warning: Error reading tasks storage ({e}). Starting with empty list.", file=sys.stderr)
            return []

    def save_tasks(self, tasks_data: list):
        """
        Saves a list of tasks (as dictionaries) to the JSON file.
        """
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(tasks_data, f, indent=2)
        except Exception as e:
            print(f"Error saving tasks to storage: {e}", file=sys.stderr)
