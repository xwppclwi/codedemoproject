import React, { useState, useEffect } from 'react';
import './App.css';

// 任务管理应用主组件
function App() {
  const [tasks, setTasks] = useState([]);
  const [newTask, setNewTask] = useState('');
  const [loading, setLoading] = useState(false);

  // 获取任务列表
  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    setLoading(true);
    try {
      const response = await fetch('/api/tasks');
      const data = await response.json();
      setTasks(data.tasks || []);
    } catch (error) {
      console.error('获取任务失败:', error);
    }
    setLoading(false);
  };

  // 添加任务
  const addTask = async () => {
    if (!newTask.trim()) return;

    try {
      const response = await fetch('/api/tasks', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title: newTask })
      });

      if (response.ok) {
        setNewTask('');
        fetchTasks();
      }
    } catch (error) {
      console.error('添加任务失败:', error);
    }
  };

  // 完成任务
  const completeTask = async (id) => {
    try {
      await fetch(`/api/tasks/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status: 'completed' })
      });
      fetchTasks();
    } catch (error) {
      console.error('更新任务失败:', error);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>📝 任务管理系统</h1>
      </header>

      <main className="App-main">
        <div className="task-input">
          <input
            type="text"
            value={newTask}
            onChange={(e) => setNewTask(e.target.value)}
            placeholder="输入新任务..."
            onKeyPress={(e) => e.key === 'Enter' && addTask()}
          />
          <button onClick={addTask}>添加</button>
        </div>

        {loading ? (
          <p>加载中...</p>
        ) : (
          <ul className="task-list">
            {tasks.map(task => (
              <li key={task.id} className={task.status}>
                <span>{task.title}</span>
                <button onClick={() => completeTask(task.id)}>
                  完成
                </button>
              </li>
            ))}
          </ul>
        )}
      </main>
    </div>
  );
}

export default App;
