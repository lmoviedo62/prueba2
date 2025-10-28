from flask import Blueprint, render_template, request, redirect, url_for
from models import Task

todo_controller = Blueprint('todo_controller', __name__)

# Datos ficticios para las tareas
tasks = [
    Task(1, 'Comprar leche'),
    Task(2, 'Estudiar Python'),
    Task(3, 'Leer libro de Flask'),
]

# Vista principal (listar tareas)
@todo_controller.route('/')
def index():
    return render_template('index.html', tasks=tasks)

# Ruta para agregar una tarea
@todo_controller.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title')
    new_task = Task(len(tasks) + 1, title)
    tasks.append(new_task)
    return redirect(url_for('todo_controller.index'))

# Ruta para marcar una tarea como completada
@todo_controller.route('/complete/<int:id>', methods=['GET'])
def complete_task(id):
    task = next((task for task in tasks if task.id == id), None)
    if task:
        task.done = True
    return redirect(url_for('todo_controller.index'))

# Ruta para eliminar una tarea
@todo_controller.route('/delete/<int:id>', methods=['GET'])
def delete_task(id):
    global tasks
    tasks = [task for task in tasks if task.id != id]
    return redirect(url_for('todo_controller.index'))
