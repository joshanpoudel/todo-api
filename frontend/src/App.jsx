import { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [todos, setTodos] = useState([]);
  const [title, setTitle] = useState("");
  const [editingId, setEditingId] = useState(null);

  useEffect(() => {
    fetch("http://localhost:8000/todos")
      .then((res) => res.json())
      .then(setTodos);
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!title.trim()) return;

    if (editingId) {
      await fetch(`http://localhost:8000/todos/${editingId}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
    } else {
      await fetch("http://localhost:8000/todos", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
    }

    setTitle("");
    setEditingId(null);

    const updated = await fetch("http://localhost:8000/todos").then((res) =>
      res.json(),
    );
    setTodos(updated);
  };

  const handleDelete = async (id) => {
    await fetch(`http://localhost:8000/todos/${id}`, { method: "DELETE" });
    setTodos(todos.filter((t) => t.id !== id));
  };

  const handleEdit = (todo) => {
    setTitle(todo.title);
    setEditingId(todo.id);
  };

  return (
    <div className="container">
      <h1>Todo App</h1>

      <form onSubmit={handleSubmit} className="form">
        <input
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Enter todo"
        />
        <button type="submit">{editingId ? "Update" : "Add"}</button>
      </form>

      <ul className="todo-list">
        {todos.map((todo) => (
          <li key={todo.id} className="todo-item">
            <span>{todo.title}</span>
            <div className="actions">
              <button onClick={() => handleEdit(todo)} className="edit">
                Edit
              </button>
              <button onClick={() => handleDelete(todo.id)} className="delete">
                Delete
              </button>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
