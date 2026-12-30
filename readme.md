# To-Do List — My Starter Project

A simple task management web application built with **Python and Flask**.

This project is my first hands-on attempt at building a web application using Flask. I started it with a simple idea: I wanted a place where I could keep track of the work I needed to do, update my progress, and manage my daily tasks in a more organized way.

Rather than building something complicated, I decided to create a small application and use it as an opportunity to understand how a Python-based web application works from the ground up.

## About the Project

The idea behind this project is quite simple.

When working on multiple things, it can become difficult to keep track of what needs to be done, what is currently in progress, and what has already been completed.

I wanted to build a small tool that would help me organize these tasks in one place.

This application allows users to create an account, log in, add their tasks, and update each task as they make progress.

It is primarily a **learning project**, but I also wanted to build something practical that I could actually use.

## Features

- **User Registration and Login:** Users can create an account and access their own task list.
- **Password Security:** Passwords are stored as secure password hashes rather than plain text.
- **Task Management:** Add tasks, view them, and clear the task list when needed.
- **Task Progress Tracking:** Move tasks through three simple statuses:
  - Pending
  - Working
  - Done
- **User-Specific Tasks:** Each user manages their own tasks.
- **Input Validation:** Basic validation to prevent empty or excessively long inputs.
- **CSRF Protection:** Protects form submissions against cross-site request forgery.
- **Responsive Interface:** A simple interface designed to work across different screen sizes.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| Flask-SQLAlchemy | Database interaction and ORM |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling and responsive layout |
| JavaScript | Frontend functionality |
| Flask-WTF | CSRF protection |
| python-dotenv | Environment variable management |

## Project Structure

```text
To-Do-list/
│
├── app/
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── tasks.py
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── script.js
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── tasks.html
│   │   └── 404.html
│   │
│   ├── __init__.py
│   └── models.py
│
├── instance/
│   └── todo.db
│
├── .env
├── .gitignore
├── requirements.txt
└── run.py
```

## Getting Started

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone git clone https://github.com/Suraj-M1000/To-Do-list.git
cd To-Do-list
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
```

Replace the example value with a securely generated secret key.

### 5. Run the Application

```bash
python run.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

The database tables are created automatically when the application starts.

## What I Learned

Since this was my first Flask project, the main objective was not simply to make a task manager. It was to understand how different parts of a web application work together.

While developing this application, I got hands-on experience with:

- Understanding Flask's application structure and application factory pattern.
- Working with routes and Blueprints.
- Creating database models and relationships using SQLAlchemy.
- Implementing user registration, login, and logout.
- Understanding password hashing and session management.
- Handling form submissions and validating user input.
- Connecting HTML templates with Flask using Jinja2.
- Using environment variables to manage application configuration.
- Organizing frontend files using HTML, CSS, and JavaScript.

Most importantly, this project helped me move from writing standalone Python programs to understanding how Python can be used to build interactive web applications.

## Project Scope

This is a small learning project, not a full-scale productivity or time-tracking application.

The focus is on practicing Flask fundamentals and building a functional application with a clean structure. Features such as detailed time tracking, scheduling, reminders, and advanced analytics are outside its current scope.

## Final Note

Every project starts somewhere, and this one started with a simple idea: build something useful while learning something new.

This To-Do List application represents my first step into Flask development. It gave me an opportunity to experiment, make mistakes, understand how things connect, and turn what I was learning into something functional.

There is still plenty to learn, but that is exactly what makes projects like this worthwhile.

**Built as a learning project while exploring Python and Flask.**
