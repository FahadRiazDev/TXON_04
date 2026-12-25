
#Task Manager Application

## Project Description

This is a simple web-based Task Manager application
developed using Python, Flask, and SQLite.

The application allows users to manage their daily tasks
through an interactive and user-friendly web interface.

## Features

- Add new tasks.
- View all tasks.
- Mark tasks as completed.
- Undo completed tasks and mark them as pending again.
- Delete tasks.
- Display total, pending, and completed task counts.
- Store tasks permanently using SQLite.
- Retain tasks after restarting the application.
- Responsive user interface.

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML5
- CSS3
- Git and GitHub

## Project Structure

TXON_04/
- app.py
- requirements.txt
- README.md
- .gitignore
- tasks.db (automatically generated)
- templates/
    - index.html
- static/
    - style.css

## Database

This application uses SQLite for data persistence.

The database file is named tasks.db.

The application automatically creates the database
and tasks table when it starts for the first time.

Tasks are stored permanently in the database.

## How to Use

1. Open the application in your browser.
2. Enter a task in the input field.
3. Click Add Task.
4. Click Complete to mark a task as completed.
5. Click Undo to mark a completed task as pending.
6. Click Delete to remove a task.

## Author
- Fahad Riaz
