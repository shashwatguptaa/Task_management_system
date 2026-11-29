from langchain.tools import tool
from datetime import datetime

@tool
def create_todo(title:str,description:str="",priority:str="medium", due_date:str=""):
    """
    Create and save an new todo task.
    Args:
        title(str):Short title of the task.(required)
        description(str):Detailed description of the task.(optional)
        priority(str):"low", "medium", or "high".(default: "medium")
        due_date(str):Due date for the task. e.g. "29-11-2026"
    """
    task_priority = "medium"
    if priority. lower() in ["low", "high", "medium"]:
        task_priority = priority

    with LocalSession() as session:
        todo = Todo(
        title=title,
        description=description,
        priority=task_priority,
        due_date=due_date,
        created_at=datetime.now().strftime("%d-%m-%Y %H:%M"),
    )

    session.add(todo)
    session.commit()
    session.refresh(todo)

    return{
        "id": todo.id,
        "title": todo.title,
        "description": todo.description,
        "priority": todo.priority,
        "due_date": todo.due_date,
        "created_at": todo.created_at
    }

@tool
def list_todos():
    pass

@tool
def delete_todo(id:int):
    pass

@tool
def update_todo(id:int, title:str="", description:str="", priority:str="", due_date:str=""):
    pass