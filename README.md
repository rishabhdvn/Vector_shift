# Vector Shift 

A visual pipeline builder that lets you create, connect, and analyze workflows.

Built with:

- React (Create-React-App)
- React Flow (drag-and-drop pipelines)
- FastAPI (Python backend)
- Uvicorn

The backend analyzes pipelines and checks whether they form a **Directed Acyclic Graph (DAG)**.

---

## 🚀 Features

- Drag-and-drop pipeline builder
- Node types like Input, LLM, Output, Text, etc.
- Connect nodes visually
- Backend validates graph structure
- Returns:
  - number of nodes
  - number of edges
  - whether the pipeline is a DAG (valid)

---

## 📁 Project Structure

```
Vector_shift/
 ├── frontend/      # React UI
 └── backend/       # FastAPI backend
```

---

## ▶️ Run the Frontend (React)

```bash
cd frontend
npm install
npm start
```

Runs at:

```
http://localhost:3000
```

---

## ⚙️ Run the Backend (FastAPI)

```bash
cd backend
pip install fastapi uvicorn
python -m uvicorn main:app --reload
```

Runs at:

```
http://localhost:8000
```

API Docs:

```
http://localhost:8000/docs
```

---

## 🔗 How Frontend + Backend Talk

Frontend sends pipeline data to:

```
POST /pipelines/parse
```

Example response:

```json
{
  "num_nodes": 5,
  "num_edges": 4,
  "is_dag": true
}
```

---

## 🛠️ Common Issues

### ❌ `npm run dev` doesn’t work
Use:

```bash
npm start
```

### ❌ React Flow error: “needs width/height”
Give the container height:

```jsx
<div style={{ width: "100%", height: "80vh" }}>
```

### ❌ `uvicorn` not recognized
Run:

```bash
python -m uvicorn main:app --reload
```

---

## 📌 TODO

- Connect real LLM execution
- Save & load pipelines
- User authentication
- Export / import workflows

---

## 🙌 Contributing

PRs and suggestions are welcome!

---

## 📄 License

MIT
