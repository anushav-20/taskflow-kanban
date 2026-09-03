import React, { useEffect, useState } from "react";
import axios from "axios";
import io from "socket.io-client";

const API = "http://localhost:5000/api";
const socket = io("http://localhost:5000");

const COLUMNS = [
  { key: "todo", label: "To Do" },
  { key: "in_progress", label: "In Progress" },
  { key: "done", label: "Done" },
];

export default function App() {
  const [boardId, setBoardId] = useState(null);
  const [tasks, setTasks] = useState([]);
  const [newTitle, setNewTitle] = useState("");
  const [priority, setPriority] = useState("medium");

  useEffect(() => {
    axios.get(`${API}/boards`).then((res) => {
      if (res.data.length) setBoardId(res.data[0].id);
    });
  }, []);

  useEffect(() => {
    if (!boardId) return;
    axios.get(`${API}/boards/${boardId}/tasks`).then((res) => setTasks(res.data));
    socket.emit("join_board", { board_id: boardId });

    socket.on("task_created", (t) => setTasks((prev) => [...prev, t]));
    socket.on("task_updated", (t) =>
      setTasks((prev) => prev.map((x) => (x.id === t.id ? t : x)))
    );
    socket.on("task_deleted", ({ id }) =>
      setTasks((prev) => prev.filter((x) => x.id !== id))
    );

    return () => {
      socket.off("task_created");
      socket.off("task_updated");
      socket.off("task_deleted");
    };
  }, [boardId]);

  const addTask = async () => {
    if (!newTitle.trim()) return;
    await axios.post(`${API}/boards/${boardId}/tasks`, {
      title: newTitle,
      priority,
      status: "todo",
    });
    setNewTitle("");
  };

  const moveTask = async (task, newStatus) => {
    await axios.patch(`${API}/tasks/${task.id}`, { status: newStatus });
  };

  const deleteTask = async (id) => {
    await axios.delete(`${API}/tasks/${id}`);
  };

  const onDrop = (e, status) => {
    const taskId = Number(e.dataTransfer.getData("taskId"));
    const task = tasks.find((t) => t.id === taskId);
    if (task) moveTask(task, status);
  };

  return (
    <div className="app">
      <header>
        <h1>🗂️ TaskFlow</h1>
        <p>Real-time collaborative kanban board</p>
      </header>

      <div className="add-task-bar">
        <input
          placeholder="Add a new task..."
          value={newTitle}
          onChange={(e) => setNewTitle(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && addTask()}
        />
        <select value={priority} onChange={(e) => setPriority(e.target.value)}>
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
        <button onClick={addTask}>Add Task</button>
      </div>

      <div className="board">
        {COLUMNS.map((col) => (
          <div
            key={col.key}
            className="column"
            onDragOver={(e) => e.preventDefault()}
            onDrop={(e) => onDrop(e, col.key)}
          >
            <h2>{col.label}</h2>
            {tasks
              .filter((t) => t.status === col.key)
              .map((task) => (
                <div
                  key={task.id}
                  className={`card priority-${task.priority}`}
                  draggable
                  onDragStart={(e) => e.dataTransfer.setData("taskId", task.id)}
                >
                  <div className="card-title">{task.title}</div>
                  {task.description && <p>{task.description}</p>}
                  <div className="card-footer">
                    <span className="badge">{task.priority}</span>
                    <button onClick={() => deleteTask(task.id)}>✕</button>
                  </div>
                </div>
              ))}
          </div>
        ))}
      </div>
    </div>
  );
}
