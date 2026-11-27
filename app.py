import os
import secrets

from datetime import date
from pathlib import Path

from flask import (
    Flask, jsonify, render_template,
    request, session
)


from sqlalchemy import create_engine, select, or_, text
from sqlalchemy.orm import Session

from models import Base, Task


# Input validation

def validate(data, creating=False):

    if not isinstance(data, dict):
        raise ValueError("Send a JSON object")

    allowed = {
        "title", "description", "priority",
        "completed", "due_date"
    }

    if data.keys() - allowed:
        raise ValueError("Unknown task field")

    if creating and "title" not in data:
        raise ValueError("Title is required")

    result = {}

    for key, value in data.items():
        if key == "title":
            if (
                not isinstance(value, str)
                or not value.strip()
                or len(value.strip()) > 150
            ):
                raise ValueError(
                    "Title must contain 1 to 150 characters"
                )

            value = value.strip()

        elif key == "description":
            if not isinstance(value, str) or len(value) > 2000:
                raise ValueError("Invalid description")

        elif key == "priority":
            if value not in ("low", "medium", "high"):
                raise ValueError("Invalid priority")

        elif key == "completed":
            if not isinstance(value, bool):
                raise ValueError("Completed must be true or false")

        elif key == "due_date":
            if value in (None, ""):
                value = None
            else:
                try:
                    if not isinstance(value, str):
                        raise ValueError()

                    parsed = date.fromisoformat(value)

                    if parsed.isoformat() != value:
                        raise ValueError()

                    value = parsed

                except ValueError:
                    raise ValueError(
                        "Due date must be YYYY-MM-DD"
                    )

        result[key] = value

    return result


# Application configuration

def create_app(config=None):

    app = Flask(__name__)

    database_url = os.getenv(
        "DATABASE_URL",
        "sqlite:///" + str(
            Path(__file__).resolve().parent / "tasks.db"
        )
    )

    app.config.update(
        DATABASE_URL=database_url,
        SECRET_KEY=os.getenv(
            "SECRET_KEY", "local-dev-only-change-me"
        ),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.getenv("RENDER") == "true",
        MAX_CONTENT_LENGTH=32 * 1024
    )

    if config:
        app.config.update(config)

    if os.getenv("RENDER") == "true" and not app.testing:
        if not os.getenv("SECRET_KEY") or not os.getenv("DATABASE_URL"):
            raise RuntimeError(
                "Set SECRET_KEY and DATABASE_URL"
            )

    url = app.config["DATABASE_URL"]

    if url.startswith("postgres://"):
        url = url.replace(
            "postgres://", "postgresql+psycopg://", 1
        )

    elif url.startswith("postgresql://"):
        url = url.replace(
            "postgresql://", "postgresql+psycopg://", 1
        )

    engine = create_engine(url, pool_pre_ping=True)

    Base.metadata.create_all(engine)

    app.extensions["task_engine"] = engine

    def owner():
        if "owner" not in session:
            session["owner"] = secrets.token_hex(32)
        return session["owner"]

    def get_task(db, task_id):
        return db.scalar(
            select(Task).where(
                Task.id == task_id,
                Task.owner == owner()
            )
        )

    def error(message, status):
        return jsonify({"error": message}), status

    @app.errorhandler(413)
    def too_large(exc):
        return error("Request body is too large", 413)


    # Home page

    @app.get("/")
    def home():
        owner()
        return render_template("index.html")


    # CREATE - Add a task

    @app.post("/api/tasks")
    def create_task():

        try:
            values = validate(
                request.get_json(silent=True),
                creating=True
            )

        except ValueError as exc:
            return error(str(exc), 400)

        with Session(engine) as db:

            task = Task(owner=owner(), **values)

            db.add(task)
            db.commit()

            return jsonify(task.to_dict()), 201


    # READ - Get all tasks

    @app.get("/api/tasks")
    def list_tasks():

        stmt = select(Task).where(
            Task.owner == owner()
        )

        status = request.args.get("status", "all")
        priority = request.args.get("priority", "all")
        query = request.args.get("q", "").strip()[:150]

        if status not in ("all", "pending", "completed"):
            return error("Invalid status", 400)

        if status != "all":
            stmt = stmt.where(
                Task.completed == (status == "completed")
            )

        if priority not in ("all", "low", "medium", "high"):
            return error("Invalid priority", 400)

        if priority != "all":
            stmt = stmt.where(Task.priority == priority)

        if query:
            stmt = stmt.where(
                or_(
                    Task.title.icontains(query, autoescape=True),
                    Task.description.icontains(query, autoescape=True)
                )
            )

        with Session(engine) as db:

            tasks = db.scalars(
                stmt.order_by(Task.id.desc())
            ).all()

            return jsonify([
                task.to_dict() for task in tasks
            ])


    # READ - Get a single task

    @app.get("/api/tasks/<int:task_id>")
    def read_task(task_id):

        with Session(engine) as db:

            task = get_task(db, task_id)

            if not task:
                return error("Task not found", 404)

            return jsonify(task.to_dict())


    # UPDATE - Modify a task

    @app.patch("/api/tasks/<int:task_id>")
    def update_task(task_id):

        try:
            values = validate(
                request.get_json(silent=True)
            )

            if not values:
                raise ValueError("Provide at least one field")

        except ValueError as exc:
            return error(str(exc), 400)

        with Session(engine) as db:

            task = get_task(db, task_id)

            if not task:
                return error("Task not found", 404)

            for key, value in values.items():
                setattr(task, key, value)

            db.commit()

            return jsonify(task.to_dict()), 200


    # DELETE - Remove a task

    @app.delete("/api/tasks/<int:task_id>")
    def delete_task(task_id):

        with Session(engine) as db:

            task = get_task(db, task_id)

            if not task:
                return error("Task not found", 404)

            db.delete(task)
            db.commit()

            return "", 204


    # Health check

    @app.get("/health")
    def health():
        with Session(engine) as db:
            db.execute(text("SELECT 1"))
        return jsonify(status="ok")


    return app


if __name__ == "__main__":
    create_app().run(debug=True)