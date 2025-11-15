from storage import save_tasks, load_tasks
from datetime import datetime

def add_task(name, time_str):
    tasks = load_tasks()
    new_task = {
        'name': name,
        'time': time_str,
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return f"Task '{name}' added for {time_str}."

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        return "No tasks found."
    lines = []
    for idx, task in enumerate(tasks, start=1):
        lines.append(f"{idx}. {task['name']} – Time: {task['time']} – Created At: {task['created_at']}")
    return "\n".join(lines)

def remove_task(name):
    tasks = load_tasks()
    updated = [t for t in tasks if t['name'] != name]
    if len(updated) == len(tasks):
        return f"No task found with name '{name}'."
    save_tasks(updated)
    return f"Task '{name}' removed."
