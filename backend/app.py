"""TaskFlow - Real-Time Collaborative Kanban Board (Flask + Flask-SocketIO + SQLite)"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO, join_room
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///taskflow.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "dev-secret-key"

db = SQLAlchemy(app)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")


class Board(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    tasks = db.relationship("Task", backref="board", cascade="all, delete-orphan")

    def to_dict(self):
        return {"id": self.id, "name": self.name}


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default="")
    status = db.Column(db.String(20), default="todo")
    priority = db.Column(db.String(10), default="medium")
    board_id = db.Column(db.Integer, db.ForeignKey("board.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "description": self.description,
                "status": self.status, "priority": self.priority, "board_id": self.board_id}


@app.route("/api/boards", methods=["GET", "POST"])
def boards():
    if request.method == "POST":
        data = request.get_json()
        board = Board(name=data.get("name", "Untitled Board"))
        db.session.add(board)
        db.session.commit()
        return jsonify(board.to_dict()), 201
    return jsonify([b.to_dict() for b in Board.query.all()])


@app.route("/api/boards/<int:board_id>/tasks", methods=["GET", "POST"])
def board_tasks(board_id):
    if request.method == "POST":
        data = request.get_json()
        task = Task(title=data["title"], description=data.get("description", ""),
                    priority=data.get("priority", "medium"), status=data.get("status", "todo"),
                    board_id=board_id)
        db.session.add(task)
        db.session.commit()
        socketio.emit("task_created", task.to_dict(), to=f"board_{board_id}")
        return jsonify(task.to_dict()), 201
    tasks = Task.query.filter_by(board_id=board_id).all()
    return jsonify([t.to_dict() for t in tasks])


@app.route("/api/tasks/<int:task_id>", methods=["PATCH", "DELETE"])
def task_detail(task_id):
    task = Task.query.get_or_404(task_id)
    if request.method == "DELETE":
        board_id = task.board_id
        db.session.delete(task)
        db.session.commit()
        socketio.emit("task_deleted", {"id": task_id}, to=f"board_{board_id}")
        return "", 204
    data = request.get_json()
    for field in ("title", "description", "status", "priority"):
        if field in data:
            setattr(task, field, data[field])
    db.session.commit()
    socketio.emit("task_updated", task.to_dict(), to=f"board_{task.board_id}")
    return jsonify(task.to_dict())


@socketio.on("join_board")
def handle_join(data):
    join_room(f"board_{data['board_id']}")


def seed():
    if not Board.query.first():
        b = Board(name="My First Board")
        db.session.add(b)
        db.session.commit()
        demo = [
            ("Design landing page", "Create wireframes and mockups", "todo", "high"),
            ("Set up CI/CD pipeline", "GitHub Actions + Docker", "in_progress", "medium"),
            ("Write API documentation", "Document all REST endpoints", "done", "low"),
        ]
        for title, desc, status, priority in demo:
            db.session.add(Task(title=title, description=desc, status=status, priority=priority, board_id=b.id))
        db.session.commit()


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        seed()
    socketio.run(app, debug=True, port=5000)
