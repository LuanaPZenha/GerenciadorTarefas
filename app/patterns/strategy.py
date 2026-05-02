from abc import ABC, abstractmethod
from typing import List
from app.models.task import Task


class SortStrategy(ABC):
    @abstractmethod
    def sort(self, tasks: List[Task]) -> List[Task]:
        pass


class PrioritySortStrategy(SortStrategy):
    def sort(self, tasks: List[Task]) -> List[Task]:
        priority_order = {"high": 0, "medium": 1, "low": 2}
        return sorted(tasks, key=lambda x: priority_order.get(x.priority, 3))


class DateSortStrategy(SortStrategy):
    def sort(self, tasks: List[Task]) -> List[Task]:
        return sorted(tasks, key=lambda x: x.created_at, reverse=True)


class CategorySortStrategy(SortStrategy):
    def sort(self, tasks: List[Task]) -> List[Task]:
        return sorted(tasks, key=lambda x: x.category.lower())


class TaskSorter:
    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: SortStrategy):
        self.strategy = strategy

    def sort_tasks(self, tasks: List[Task]) -> List[Task]:
        return self.strategy.sort(tasks)
