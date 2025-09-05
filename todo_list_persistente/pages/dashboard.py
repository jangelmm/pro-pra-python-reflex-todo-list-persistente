"""Dashboard page with todo list."""
import reflex as rx
from ..auth.components import auth_navbar
from ..todo.components import todo_list, add_todo

def dashboard_page():
    """Dashboard page component."""
    return rx.vstack(
        auth_navbar(),
        rx.heading("My Todo List", size="7"),
        add_todo(),
        todo_list(),
        spacing="5",
        padding="2em",
    )