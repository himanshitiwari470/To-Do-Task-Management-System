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
The app uses SQLite. The database is stored in `instance/tasks.db`. Do not delete this file if you want to keep the existing task records.

## Project Structure
```text
todo_app/
|-- app.py
|-- requirements.txt
|-- README.md
|-- instance/
|   `-- tasks.db
|-- static/
|   `-- style.css
`-- templates/
    |-- base.html
    |-- index.html
    `-- edit.html
```
