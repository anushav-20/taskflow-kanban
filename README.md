# TaskFlow - Real-Time Collaborative Kanban Board

A full-stack project management tool where teams can create tasks, drag them across
`To Do -> In Progress -> Done`, and see updates from teammates instantly - no page refresh needed.

**Tech Stack:** Flask, Flask-SocketIO, SQLAlchemy, SQLite, React.js, Vite, Socket.IO Client, Axios

## Features
- Drag-and-drop kanban board with three workflow columns
- Real-time sync across all connected clients via WebSockets (Socket.IO)
- REST API for boards and tasks (CRUD)
- Task priority levels (low / medium / high) with color-coded cards
- SQLite persistence via SQLAlchemy ORM

## Architecture
```
taskflow-kanban/
|-- backend/
| |-- app.py # Flask app, REST routes, Socket.IO events, models
| `-- requirements.txt
`-- frontend/
 |-- src/
 | |-- App.jsx # Kanban board UI + drag/drop + socket listeners
 | |-- main.jsx
 | `-- index.css
 |-- index.html
 |-- package.json
 `-- vite.config.js
```

## Screenshots

Add your own screenshots here once you run the app locally - for example,
the main dashboard view and one key interaction (e.g. a completed action or
a filled-in result). Save images under an `images/` folder and reference them
like: `![Dashboard](images/dashboard.png)`

## Getting Started

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Server runs on `http://localhost:5000`

### Frontend
```bash
cd frontend
npm install
npm run dev
```
App runs on `http://localhost:5173`

## API Endpoints
| Method | Endpoint | Description |
|--------|----------------------------------|-----------------------|
| GET | `/api/boards` | List all boards |
| POST | `/api/boards` | Create a board |
| GET | `/api/boards/<id>/tasks` | List tasks on a board |
| POST | `/api/boards/<id>/tasks` | Create a task |
| PATCH | `/api/tasks/<id>` | Update a task |
| DELETE | `/api/tasks/<id>` | Delete a task |

## Roadmap
- [ ] User authentication (JWT) and multi-user boards
- [ ] Task comments and activity log
- [ ] Deployment on AWS Elastic Beanstalk

---
Built by **Anusha V** - [LinkedIn](https://www.linkedin.com/in/anushav20)
