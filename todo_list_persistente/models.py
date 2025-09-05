"""Database models for the Todo App."""
import reflex as rx
from datetime import datetime

class User(rx.Model, table=True):
    """User model for authentication."""
    username: str
    email: str
    password: str
    created_at: datetime = datetime.now()

class Todo(rx.Model, table=True):
    """Todo item model."""
    title: str
    completed: bool = False
    created_at: datetime = datetime.now()
    user_id: int  # Foreign key to user