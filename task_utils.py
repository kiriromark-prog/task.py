from datetime import datetime
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    cleaned_title = validate_task_title(title)
    cleaned_description = validate_task_description(description)
    parsed_due_date = validate_due_date(due_date)

    task = {
        "title": cleaned_title,
        "description": cleaned_description,
        "due_date": parsed_due_date.strftime("%Y-%m-%d"),
        "completed": False,
    }
    tasks.append(task)
    return task
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int):
        raise TypeError("Task index must be an integer.")

    if index < 1 or index > len(tasks):
        raise IndexError("Task index is out of range.")

    tasks[index - 1]["completed"] = True
    return tasks[index - 1]
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    return [task for task in tasks if not task.get("completed", False)]

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    total_tasks = len(tasks)
    if total_tasks == 0:
        return 0.0

    completed_tasks = sum(1 for task in tasks if task.get("completed", False))
    progress = (completed_tasks / total_tasks) * 100
    return round(progress, 2)
