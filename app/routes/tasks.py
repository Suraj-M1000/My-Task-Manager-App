
from flask import Blueprint, render_template, flash, session, request, redirect, url_for
from sqlalchemy.exc import SQLAlchemyError

from app import db
from app.models import User, Task
from app.routes import login_required

tasks_bp = Blueprint('tasks', __name__)


def get_current_user():
    user = db.session.get(User, session.get("user_id"))

    if user is None:
        session.clear()
        flash("Your session is no longer valid. Please log in again.", "warning")
        return None

    return user


@tasks_bp.route("/")
@login_required
def view_tasks():
    user = get_current_user()

    if user is None:
        return redirect(url_for("auth.login"))

    tasks = Task.query.filter_by(user_id=user.id).all()

    return render_template("tasks.html", tasks=tasks)


@tasks_bp.route("/add", methods=["POST"])
@login_required
def add_task():
    user = get_current_user()

    if user is None:
        return redirect(url_for("auth.login"))

    title = request.form.get("title", "").strip()

    if not title:
        flash("Task title cannot be empty.", "danger")
        return redirect(url_for("tasks.view_tasks"))

    if len(title) > 100:
        flash("Task title cannot exceed 100 characters.", "danger")
        return redirect(url_for("tasks.view_tasks"))

    new_task = Task(
        title=title,
        status="Pending",
        user_id=user.id
    )

    try:
        db.session.add(new_task)
        db.session.commit()
        flash("Task added!", "success")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Unable to add task. Please try again.", "danger")

    return redirect(url_for("tasks.view_tasks"))


@tasks_bp.route("/toggle/<int:task_id>", methods=["POST"])
@login_required
def toggle_status(task_id):
    user = get_current_user()

    if user is None:
        return redirect(url_for("auth.login"))

    task = Task.query.filter_by(
        id=task_id,
        user_id=user.id
    ).first()

    if task:
        if task.status == "Pending":
            task.status = "Working"
        elif task.status == "Working":
            task.status = "Done"
        else:
            task.status = "Pending"

        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            flash("Unable to update task. Please try again.", "danger")

    return redirect(url_for("tasks.view_tasks"))


@tasks_bp.route("/clear", methods=["POST"])
@login_required
def clear_tasks():
    user = get_current_user()

    if user is None:
        return redirect(url_for("auth.login"))

    try:
        Task.query.filter_by(user_id=user.id).delete()
        db.session.commit()
        flash("All tasks cleared!", "info")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Unable to clear tasks. Please try again.", "danger")

    return redirect(url_for("tasks.view_tasks"))
