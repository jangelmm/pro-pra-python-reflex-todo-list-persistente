"""State management for todo items."""
import reflex as rx
from ..models import Todo
from ..auth.state import AuthState

class TodoState(AuthState):
    """State for managing todo items."""
    
    new_todo: str = ""
    todos: list[Todo] = []
    
    def add_todo(self):
        """Add a new todo item."""
        if self.new_todo.strip() == "":
            return
        
        with rx.session() as session:
            session.add(
                Todo(
                    title=self.new_todo,
                    user_id=self.current_user.id,
                )
            )
            session.commit()
        
        self.new_todo = ""
        return self.get_todos()
    
    def get_todos(self):
        """Get all todo items for the current user."""
        if not self.is_authenticated:
            return
        
        with rx.session() as session:
            self.todos = session.exec(
                Todo.select().where(Todo.user_id == self.current_user.id)
            ).all()
    
    def toggle_todo(self, todo_id: int):
        """Toggle the completed status of a todo item."""
        with rx.session() as session:
            todo = session.exec(
                Todo.select().where(Todo.id == todo_id)
            ).first()
            if todo:
                todo.completed = not todo.completed  # Alterna el estado
                session.add(todo)
                session.commit()
        return self.get_todos()  # Vuelve a cargar la lista
        
    
    def delete_todo(self, todo_id: int):
        """Delete a todo item."""
        with rx.session() as session:
            todo = session.exec(
                Todo.select().where(Todo.id == todo_id)
            ).first()
            if todo:
                session.delete(todo)
                session.commit()
        return self.get_todos()
    
    def on_load(self):
        """Load todos when the page loads."""
        if self.is_authenticated:
            self.get_todos()