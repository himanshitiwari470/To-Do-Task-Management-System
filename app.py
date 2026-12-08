from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import date, datetime
from collections import defaultdict

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Task Model
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    date = db.Column(db.Date, nullable=True)
    time = db.Column(db.String(10), nullable=True)
    completed = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Task {self.id} - {self.content}>'

# Create DB tables
with app.app_context():
    db.create_all()

# Home / Dashboard
@app.route('/')
def index():
    tasks = Task.query.order_by(Task.date.asc(), Task.time.asc()).all()
    current_date = date.today()

    # Dashboard stats
    total_tasks = len(tasks)
    completed_tasks = sum(1 for t in tasks if t.completed)
    pending_tasks = total_tasks - completed_tasks
    overdue_tasks = sum(1 for t in tasks if t.date and t.date < current_date and not t.completed)
    upcoming_tasks = sum(1 for t in tasks if t.date and t.date > current_date and not t.completed)

    # Group tasks by date
    grouped_tasks = defaultdict(list)
    for task in tasks:
        key = task.date if task.date else 'No Date'
        grouped_tasks[key].append(task)

    grouped_tasks = dict(sorted(grouped_tasks.items(), key=lambda x: (x[0] if x[0] != 'No Date' else date.max)))

    return render_template(
        'index.html',
        grouped_tasks=grouped_tasks,
        tasks=tasks,
        current_date=current_date,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        overdue_tasks=overdue_tasks,
        upcoming_tasks=upcoming_tasks
    )

# Add Task
@app.route('/add', methods=['POST'])
def add():
    content = request.form['content']
    date_str = request.form.get('date')
    time_str = request.form.get('time')

    task_date = datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else None
    task_time = time_str if time_str else None

    new_task = Task(content=content, date=task_date, time=task_time)
    db.session.add(new_task)
    db.session.commit()
    return redirect('/')

# Complete Task
@app.route('/complete/<int:id>')
def complete(id):
    task = Task.query.get_or_404(id)
    task.completed = not task.completed
    db.session.commit()
    return redirect('/')

# Delete Task
@app.route('/delete/<int:id>')
def delete(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect('/')

# Edit Task
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    task = Task.query.get_or_404(id)
    if request.method == 'POST':
        task.content = request.form['content']
        date_str = request.form.get('date')
        time_str = request.form.get('time')

        task.date = datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else None
        task.time = time_str if time_str else None

        db.session.commit()
        return redirect('/')
    return render_template('edit.html', task=task)

if __name__ == '__main__':
    app.run(debug=True)