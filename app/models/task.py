from datetime import datetime
from typing import List, Optional


class Task:
    def __init__(
        self,
        task_id: int,
        title: str,
        description: Optional[str] = None,
        priority: str = "medium",
        category: str = "general",
        completed: bool = False,
        created_at: Optional[datetime] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority  # low, medium, high
        self.category = category
        self.completed = completed
        self.created_at = created_at or datetime.now()
        self.start_date = start_date
        self.end_date = end_date

    def to_dict(self):
        return {
            "id": self.task_id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "category": self.category,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
            "start_date": self.start_date.isoformat() if self.start_date else None,
            "end_date": self.end_date.isoformat() if self.end_date else None
        }


class TaskRepository:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add(self, task: Task) -> Task:
        self.tasks.append(task)
        return task

    def get_all(self) -> List[Task]:
        return self.tasks

    def get_by_id(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    def update(self, task: Task) -> Optional[Task]:
        for i, t in enumerate(self.tasks):
            if t.task_id == task.task_id:
                self.tasks[i] = task
                return task
        return None

    def delete(self, task_id: int) -> bool:
        for i, task in enumerate(self.tasks):
            if task.task_id == task_id:
                del self.tasks[i]
                return True
        return False

    def get_next_id(self) -> int:
        current_id = self.next_id
        self.next_id += 1
        return current_id
