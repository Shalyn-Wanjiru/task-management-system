from datetime import datetime


def validate_task_title(title):
    if len(title) == 0:
        raise ValueError("Task title cannot be empty.")

    if len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")

    return True

def validate_task_description(description):
    if len(description) > 500:
        raise ValueError("Task description cannot exceed 500 characters.")

    if len(description) == 0:
        raise ValueError("Task description cannot be empty.")

    if len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")

    return True

def validate_due_date(due_date):
    if len(due_date) != 10:
        raise ValueError("Invalid due date. Use YYYY-MM-DD.")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        raise ValueError("Invalid due date. Use YYYY-MM-DD.")
