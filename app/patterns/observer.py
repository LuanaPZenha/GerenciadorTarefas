from abc import ABC, abstractmethod
from typing import List
from app.models.task import Task


class TaskObserver(ABC):
    @abstractmethod
    def update(self, task: Task, event: str):
        pass


class TaskSubject:
    def __init__(self):
        self.observers: List[TaskObserver] = []

    def attach(self, observer: TaskObserver):
        if observer not in self.observers:
            self.observers.append(observer)

    def detach(self, observer: TaskObserver):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, task: Task, event: str):
        for observer in self.observers:
            observer.update(task, event)


class LoggingObserver(TaskObserver):
    def update(self, task: Task, event: str):
        print(f"[LOG] Task {task.task_id} ({task.title}): {event}")


class NotificationObserver(TaskObserver):
    def update(self, task: Task, event: str):
        print(f"[NOTIFICATION] Task '{task.title}' has been {event}")
