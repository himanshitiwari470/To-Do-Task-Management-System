# To-Do Task Management Web Application

A team-built task management web application using Python, Flask, HTML, CSS, Bootstrap, and SQLite.

## Features
- Add, edit, and delete tasks
- Mark tasks as completed or pending
- Set task date and time
- Dashboard counts for total, completed, pending, overdue, and upcoming tasks

## Requirements
- Python 3.10 or newer
- pip

## Run on Windows (PowerShell)
1. Open this project folder in VS Code.
2. Open Terminal > New Terminal.
3. Create a virtual environment:
   ```powershell
   py -m venv venv
   ```
4. Activate it:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, use Command Prompt terminal and run `venv\Scripts\activate.bat`, or run `python -m pip install -r requirements.txt` without activating.
5. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
6. Start the app:
   ```powershell
   python app.py
   ```
7. Open http://127.0.0.1:5000 in your browser.
8. Stop the server with Ctrl+C in the terminal.
## Database

The application uses SQLite for storing task information.

The database is stored locally in `instance/tasks.db`.
The database file is not included in this repository.

## Project Structure
```
todo_app/
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|-- static/
|   `-- style.css
`-- templates/
    |-- base.html
    |-- index.html
    `-- edit.html
```
