"""API主模块

FastAPI实现的任务管理API
"""
from fastapi import FastAPI, HTTPException, Depends
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="任务管理系统API", version="1.0.0")

# 模拟数据存储
tasks_db = {}
users_db = {}

@app.get("/")
def root():
    return {"message": "任务管理系统API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.now()}

# 任务API
@app.get("/tasks")
def list_tasks(status: Optional[str] = None):
    """获取任务列表"""
    tasks = list(tasks_db.values())
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    return {"tasks": tasks, "count": len(tasks)}

@app.post("/tasks")
def create_task(title: str, description: str = "", user_id: int = 1):
    """创建新任务"""
    task_id = len(tasks_db) + 1
    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "user_id": user_id,
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }
    tasks_db[task_id] = task
    return task

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    """获取单个任务"""
    task = tasks_db.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, title: Optional[str] = None, status: Optional[str] = None):
    """更新任务"""
    task = tasks_db.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")

    if title:
        task["title"] = title
    if status:
        task["status"] = status

    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """删除任务"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="任务不存在")
    del tasks_db[task_id]
    return {"message": "任务已删除"}
