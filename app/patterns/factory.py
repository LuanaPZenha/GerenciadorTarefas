from abc import ABC, abstractmethod
from datetime import datetime
from app.models.task import Task, TaskRepository


class TaskCreator(ABC):
    @abstractmethod
    def create_task(
        self,
        title: str,
        description: str = None,
        priority: str = "medium",
        category: str = "general",
        start_date: str = None,
        end_date: str = None
    ) -> Task:
        pass


class ConcreteTaskCreator(TaskCreator):
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def create_task(
        self,
        title: str,
        description: str = None,
        priority: str = "medium",
        category: str = "general",
        start_date: str = None,
        end_date: str = None
    ) -> Task:
        valid_priorities = ["low", "medium", "high"]
        if priority not in valid_priorities:
            priority = "medium"

        parsed_start_date = None
        parsed_end_date = None
        
        if start_date:
            try:
                parsed_start_date = datetime.fromisoformat(start_date)
            except ValueError:
                pass
        
        if end_date:
            try:
                parsed_end_date = datetime.fromisoformat(end_date)
            except ValueError:
                pass

        task_id = self.repository.get_next_id()
        task = Task(
            task_id=task_id,
            title=title,
            description=description,
            priority=priority,
            category=category,
            start_date=parsed_start_date,
            end_date=parsed_end_date
        )
        return task
