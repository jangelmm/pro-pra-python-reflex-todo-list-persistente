"""Components for todo items."""
import reflex as rx
from .state import TodoState

def todo_item(todo):
    """Render a single todo item."""
    return rx.hstack(
        rx.checkbox(
            checked=todo.completed,
            on_change=lambda value: TodoState.toggle_todo(todo.id),
        ),
        rx.cond(
            todo.completed,
            rx.text(todo.title, text_decoration="line-through"),
            rx.text(todo.title),
        ),
        rx.button(
            rx.icon("trash-2"),
            on_click=lambda: TodoState.delete_todo(todo.id),
        ),
        spacing="2",
    )

def todo_list():
    """Render the list of todo items."""
    return rx.cond(
        TodoState.todos,
        rx.vstack(
            rx.foreach(TodoState.todos, todo_item),
            spacing="3",
        ),
        rx.text("No todos yet. Add one above!"),
    )

def add_todo():
    """Component to add a new todo."""
    return rx.hstack(
        rx.input(
            placeholder="Add a new todo...",
            value=TodoState.new_todo,
            on_change=TodoState.set_new_todo,
        ),
        rx.button(
            "Add",
            on_click=TodoState.add_todo,
        ),
    )