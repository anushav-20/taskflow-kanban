# TaskFlow — Real-Time Collaborative Kanban Board

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Socket.IO](https://img.shields.io/badge/Socket.IO-010101?logo=socketdotio&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white) ![React](https://img.shields.io/badge/React-61DAFB?logo=react&logoColor=white) ![Vite](https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=white)

TaskFlow is a full-stack project-management tool where teams create tasks, drag them across To Do, In Progress and Done, and see teammates' changes instantly without refreshing the page.

> **Stack:** Python · Flask · Flask-SocketIO · SQLAlchemy (SQLite) · React · Vite · Socket.IO client · Axios

---

## Contents

- [Why I built this](#why-i-built-this)
- [Screenshots](#screenshots)
- [Features](#features)
- [How it works](#how-it-works)
- [Quick start](#quick-start)
- [API](#api)
- [Scripts](#scripts)
- [Project structure](#project-structure)
- [Architecture](#architecture)
- [Testing](#testing)
- [Security](#security)
- [Deployment](#deployment)
- [Configuration](#configuration)
- [Extending the project](#extending-the-project)
- [Future improvements](#future-improvements)
- [Further documentation](#further-documentation)

---

## Why I built this

The problem this project addresses, and the approach it takes:

- **Real-time sync:** every connected client sees changes through WebSockets.
- **Clean REST API:** boards and tasks with proper verbs.
- **Drag-and-drop UI:** three workflow columns with colour-coded priorities.

## Screenshots

No screenshots have been added yet. Run the app (see [Quick start](#quick-start)) and open it in two browser tabs to see real-time sync.

## Features

| Area | What it does |
| --- | --- |
| **Board** | Drag-and-drop kanban with three columns: To Do, In Progress, Done |
| **Real time** | WebSocket (Socket.IO) sync across all connected clients |
| **REST API** | CRUD for boards and tasks |
| **Priorities** | Low, medium and high with colour-coded cards |
| **Persistence** | SQLite through the SQLAlchemy ORM |

## How it works

REST calls change data; Socket.IO tells every client about the change.

```mermaid
flowchart LR
    UI1([Client 1<br/>drags a card]) --> API[PATCH /api/tasks/id]
    API --> DB[(SQLite)]
    API --> WS[Socket.IO event]
    WS --> UI1
    WS --> UI2([Client 2 updates instantly])
```

1. The React app loads boards and tasks over the REST API.
2. Dragging a card sends a `PATCH` that updates the task in SQLite.
3. The server emits a Socket.IO event after a change, and every connected client updates its board without a refresh.

## Quick start

Requires **Python 3** and **Node.js**.

### Backend

```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Server runs on `http://localhost:5000`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

App runs on `http://localhost:5173`.

## API

Base URL `http://localhost:5000`.

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/boards` | List all boards |
| POST | `/api/boards` | Create a board |
| GET | `/api/boards/<id>/tasks` | List tasks on a board |
| POST | `/api/boards/<id>/tasks` | Create a task |
| PATCH | `/api/tasks/<id>` | Update a task |
| DELETE | `/api/tasks/<id>` | Delete a task |

## Scripts

| Command | Description |
| --- | --- |
| `python app.py` (in `backend/`) | Start the Flask API on port 5000 |
| `npm run dev` (in `frontend/`) | Start the Vite dev server with hot reload on port 5173 |
| `npm run build` (in `frontend/`) | Production build of the frontend into `frontend/dist/` |
| `npm run preview` (in `frontend/`) | Serve the production build locally |

## Project structure

```
taskflow-kanban/
├── backend/
│   ├── app.py                    # Flask app, REST routes, Socket.IO events and models
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── App.jsx               # Kanban UI, drag and drop, socket listeners
    │   ├── index.css
    │   └── main.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## Architecture

- The backend is a single module (`app.py`) holding the models, REST routes and Socket.IO events.
- The frontend is a single React component for the board that also holds the socket listeners.
- Because both are small, there is no separate service layer yet.

More detail in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Testing

There are **no automated tests yet**. The project was checked by running it and exercising the endpoints by hand. The task and board routes is kept free of Flask code so it can be unit tested directly with pytest; adding that test suite is the first item under [Future improvements](#future-improvements).

## Security

This project is a portfolio demo. What the code does and does not do:

- There is **no authentication**: every endpoint is open to anyone who can reach the server. It is a local demo, not a hardened service.
- `app.run(debug=True)` is used, which exposes the Werkzeug debugger. Never run it that way on a reachable host; use a production WSGI server instead.
- CORS is enabled for all origins (`CORS(app)`).
- Socket.IO accepts connections from any origin (`cors_allowed_origins="*"`).
- Database access goes through the SQLAlchemy ORM.
- There are no users: anyone can edit any board.

## Deployment

Not deployed anywhere. It runs locally with the Flask development server and the Vite dev server (see [Quick start](#quick-start)). For a real deployment I would serve the API with a production WSGI server (for example gunicorn) behind a reverse proxy, build the frontend with `npm run build`, set an explicit CORS allow-list, turn off debug mode and add authentication. The roadmap targets Elastic Beanstalk; that has not been done.

## Configuration

There are no environment variables. The database is a local SQLite file and the API port is 5000.

## Extending the project

- **New task field:** add a column to the model in `app.py` and a field in the card in `frontend/src/App.jsx`.
- **New real-time event:** emit it from `app.py` and handle it in the frontend.
- **More columns:** extend the status values and the board layout.

## Future improvements

What I'd build next, roughly in priority order:

1. Tests for the REST routes.
2. User authentication (JWT) and multi-user boards.
3. Task comments and an activity log.
4. Deployment on AWS Elastic Beanstalk.

## Further documentation

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): modules, data flow and the reasoning behind the main pieces
- [`CONTRIBUTING.md`](CONTRIBUTING.md): workflow, conventions and the pull request checklist
- [`CHANGELOG.md`](CHANGELOG.md)

---

Built by Anusha V · https://www.linkedin.com/in/anushav20
