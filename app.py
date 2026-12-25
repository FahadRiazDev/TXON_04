
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)

# Secret key for flash messages
app.secret_key = "task-manager-secret-key"

# SQLite database
DATABASE = "tasks.db"


# Connect to database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


# Home page: Display all tasks
@app.route("/")
def home():
    conn = get_db_connection()

    tasks = conn.execute("""
        SELECT * FROM tasks
        ORDER BY id DESC
    """).fetchall()

    total_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    completed_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE completed = 1"
    ).fetchone()[0]

    pending_tasks = total_tasks - completed_tasks

    conn.close()

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks
    )


# Add a new task
@app.route("/add_task", methods=["POST"])
def add_task():
    task_title = request.form.get("task", "").strip()

    if not task_title:
        flash("Please enter a task.", "error")
        return redirect(url_for("home"))

    conn = get_db_connection()

    conn.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (task_title,)
    )

    conn.commit()
    conn.close()

    flash("Task added successfully!", "success")

    return redirect(url_for("home"))


# Toggle task completion status
@app.route("/complete_task/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    conn = get_db_connection()

    task = conn.execute(
        "SELECT completed FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    if task is not None:
        new_status = 0 if task["completed"] else 1

        conn.execute(
            "UPDATE tasks SET completed = ? WHERE id = ?",
            (new_status, task_id)
        )

        conn.commit()

    conn.close()

    return redirect(url_for("home"))


# Delete a task
@app.route("/delete_task/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    flash("Task deleted successfully!", "success")

    return redirect(url_for("home"))


# Run Flask application
if __name__ == "__main__":
    create_table()
    app.run(debug=True)
