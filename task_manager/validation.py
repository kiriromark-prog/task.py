from datetime import datetime, date


class ValidationError(ValueError):
    """Raised when user input fails validation."""


def validate_task_title(title):
    """Validate a task title and return the cleaned string."""
    if not isinstance(title, str):
        raise ValidationError("Task title must be a string.")

    cleaned_title = title.strip()
    if not cleaned_title:
        raise ValidationError("Task title cannot be empty.")

    return cleaned_title


def validate_task_description(description):
    """Validate a task description and return the cleaned string."""
    if not isinstance(description, str):
        raise ValidationError("Task description must be a string.")

    cleaned_description = description.strip()
    if not cleaned_description:
        raise ValidationError("Task description cannot be empty.")

    if len(description) > 500:
        raise ValidationError("Task description cannot exceed 500 characters.")

    return cleaned_description


def validate_due_date(due_date):
    """Validate a due date and return a date object."""
    if due_date is None:
        raise ValidationError("Due date cannot be empty.")

    if isinstance(due_date, date) and not isinstance(due_date, datetime):
        parsed_date = due_date
    elif isinstance(due_date, str):
        try:
            parsed_date = datetime.strptime(due_date.strip(), "%Y-%m-%d").date()
        except ValueError:
            raise ValidationError("Due date must be in YYYY-MM-DD format.")
    else:
        raise ValidationError("Due date must be a string in YYYY-MM-DD format.")

    today = datetime.today().date()
    if parsed_date < today:
        raise ValidationError("Due date cannot be in the past.")

    return parsed_date
