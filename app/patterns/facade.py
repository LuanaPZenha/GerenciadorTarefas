from typing import List, Optional
from app.models.task import Task, TaskRepository
from app.patterns.factory import ConcreteTaskCreator
from app.patterns.strategy import TaskSorter, PrioritySortStrategy, DateSortStrategy, CategorySortStrategy, SortStrategy
from app.patterns.observer import TaskSubject, LoggingObserver, NotificationObserver


class TaskFacade:
    def __init__(self):
        self.repository = TaskRepository()
        self.task_creator = ConcreteTaskCreator(self.repository)
        self.subject = TaskSubject()
        self.subject.attach(LoggingObserver())
        self.subject.attach(NotificationObserver())
        self.sorter = TaskSorter(PrioritySortStrategy())

    def create_task(self, title: str, description: str = None, priority: str = "medium", category: str = "general", start_date: str = None, end_date: str = None) -> Task:
        task = self.task_creator.create_task(title, description, priority, category, start_date, end_date)
        self.repository.add(task)
        self.subject.notify(task, "created")
        return task

    def get_all_tasks(self, sort_by: str = "priority") -> List[Task]:
        tasks = self.repository.get_all()
        
        strategy_map = {
            "priority": PrioritySortStrategy(),
            "date": DateSortStrategy(),
            "category": CategorySortStrategy()
        }
        
        if sort_by in strategy_map:
            self.sorter.set_strategy(strategy_map[sort_by])
        
        return self.sorter.sort_tasks(tasks)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        return self.repository.get_by_id(task_id)

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        task = self.repository.get_by_id(task_id)
        if task:
            task.completed = not task.completed
            self.repository.update(task)
            event = "marked as completed" if task.completed else "marked as incomplete"
            self.subject.notify(task, event)
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        task = self.repository.get_by_id(task_id)
        if task:
            success = self.repository.delete(task_id)
            if success:
                self.subject.notify(task, "deleted")
            return success
        return False
