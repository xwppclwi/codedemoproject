"""数据库模型

定义用户、任务、标签等数据模型
"""
from datetime import datetime
from typing import List, Optional

class User:
    """用户模型"""
    def __init__(self, id: int, username: str, email: str):
        self.id = id
        self.username = username
        self.email = email
        self.created_at = datetime.now()
        self.tasks: List[Task] = []

class Task:
    """任务模型"""
    def __init__(self, id: int, title: str, user_id: int):
        self.id = id
        self.title = title
        self.description = ""
        self.user_id = user_id
        self.status = "pending"  # pending, in_progress, completed
        self.priority = "medium"  # low, medium, high
        self.due_date: Optional[datetime] = None
        self.created_at = datetime.now()
        self.labels: List[Label] = []

class Label:
    """标签模型"""
    def __init__(self, id: int, name: str, color: str = "#000000"):
        self.id = id
        self.name = name
        self.color = color

# 数据库连接管理
class Database:
    """简化版数据库管理"""
    def __init__(self):
        self.users = {}
        self.tasks = {}
        self.labels = {}
        self._user_id = 0
        self._task_id = 0
        self._label_id = 0

    def create_user(self, username: str, email: str) -> User:
        self._user_id += 1
        user = User(self._user_id, username, email)
        self.users[user.id] = user
        return user

    def create_task(self, title: str, user_id: int) -> Task:
        self._task_id += 1
        task = Task(self._task_id, title, user_id)
        self.tasks[task.id] = task
        return task

    def create_label(self, name: str, color: str) -> Label:
        self._label_id += 1
        label = Label(self._label_id, name, color)
        self.labels[label.id] = label
        return label
