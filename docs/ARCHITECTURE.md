# Architecture

This document explains how TaskFlow is put together. The [README](../README.md) gives the overview.

## 1. Goals

- Show real-time collaboration end to end.
- Keep the project small enough to read in one sitting.

## 2. Modules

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

## 3. Flow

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

## 4. Design notes

- REST handles writes and Socket.IO handles notification, so state lives in one place (the database).

## 5. Known limitations

- No authentication or per-user boards.
- Single-process SQLite and a single Socket.IO server.
