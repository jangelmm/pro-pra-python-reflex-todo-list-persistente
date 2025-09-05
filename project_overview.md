# Estructura del proyecto

```
todo_list_persistente
├── todo_list_persistente
│   ├── auth
│   │   ├── __init__.py
│   │   ├── components.py
│   │   └── state.py
│   ├── pages
│   │   ├── __init__.py
│   │   ├── dashboard.py
│   │   ├── login.py
│   │   └── register.py
│   ├── todo
│   │   ├── __init__.py
│   │   ├── components.py
│   │   └── state.py
│   ├── __init__.py
│   ├── models.py
│   └── todo_list_persistence.py
├── .gitignore
├── requirements.txt
├── rxconfig.py
└── script.py
```

## `.gitignore`

```text
.states
__pycache__/
*.py[cod]
.web
assets/external/
*.db
```


## `rxconfig.py`

```python
import reflex as rx

config = rx.Config(
    app_name="todo_list_persistence",
    db_url="sqlite:///reflex.db",
)
```

## `todo_list_persistente/__init__.py`

```python
```

## `todo_list_persistente/models.py`

```python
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
    user_id: int  # Foreign key to user```

## `todo_list_persistente/todo_list_persistence.py`

```python
"""Main application file for the Todo App."""
import reflex as rx
from .pages.login import login_page
from .pages.register import register_page
from .pages.dashboard import dashboard_page
from .auth.state import AuthState

app = rx.App(
    theme=rx.theme(
        appearance="dark",
        has_background=True,
        radius="medium",
        accent_color="blue",
    )
)

# Add authentication pages
app.add_page(login_page, route="/login", title="Login")
app.add_page(register_page, route="/register", title="Register")

# Add main dashboard page (requires authentication)
app.add_page(
    dashboard_page, 
    route="/", 
    on_load=AuthState.check_authentication
)```

## `todo_list_persistente/auth/__init__.py`

```python
```

## `todo_list_persistente/auth/components.py`

```python
"""Authentication components."""
import reflex as rx
from .state import AuthState

def auth_navbar():
    """Navigation bar for authentication pages."""
    return rx.box(
        rx.hstack(
            rx.heading("Todo App", size="5"),
            rx.spacer(),
            rx.cond(
                AuthState.is_authenticated,
                rx.hstack(
                    rx.text(AuthState.username),
                    rx.button("Logout", on_click=AuthState.logout),
                ),
                rx.hstack(
                    rx.link(rx.button("Login"), href="/login"),
                    rx.link(rx.button("Register"), href="/register"),
                ),
            ),
            align="center",
            justify="between",
            width="100%",
        ),
        padding="1em",
        border_bottom="1px solid #eee",
    )```

## `todo_list_persistente/auth/state.py`

```python
"""Authentication state management."""
import reflex as rx
from ..models import User

class AuthState(rx.State):
    """Authentication state."""
    
    # Authentication fields
    username: str = ""
    email: str = ""
    password: str = ""
    confirm_password: str = ""
    is_authenticated: bool = False
    auth_error: str = ""
    
    @rx.var
    def current_user(self) -> User:
        """Get the current user."""
        with rx.session() as session:
            return session.exec(
                User.select().where(User.username == self.username)
            ).first()
    
    def login(self):
        """Handle login."""
        with rx.session() as session:
            user = session.exec(
                User.select().where(User.username == self.username)
            ).first()
            
            if user and user.password == self.password:
                self.is_authenticated = True
                self.auth_error = ""
                return rx.redirect("/")
            else:
                self.auth_error = "Invalid username or password"
    
    def register(self):
        """Handle registration."""
        if self.password != self.confirm_password:
            self.auth_error = "Passwords do not match"
            return
        
        with rx.session() as session:
            # Check if username already exists
            existing_user = session.exec(
                User.select().where(User.username == self.username)
            ).first()
            
            if existing_user:
                self.auth_error = "Username already exists"
                return
            
            # Create new user
            session.add(
                User(
                    username=self.username,
                    email=self.email,
                    password=self.password,
                )
            )
            session.commit()
            
            self.is_authenticated = True
            self.auth_error = ""
            return rx.redirect("/")
    
    def logout(self):
        """Handle logout."""
        self.is_authenticated = False
        self.username = ""
        self.password = ""
        return rx.redirect("/login")
    
    def check_authentication(self):
        """Check authentication status and redirect if not authenticated."""
        if not self.is_authenticated:
            return rx.redirect("/login")```

## `todo_list_persistente/pages/__init__.py`

```python
"""Pages package."""
from .dashboard import dashboard_page
from .login import login_page
from .register import register_page```

## `todo_list_persistente/pages/dashboard.py`

```python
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
    )```

## `todo_list_persistente/pages/login.py`

```python
"""Login page."""
import reflex as rx
from ..auth.state import AuthState
from ..auth.components import auth_navbar

def login_form():
    """Login form component."""
    return rx.vstack(
        rx.heading("Login", size="7"),
        rx.cond(
            AuthState.auth_error != "",
            rx.callout(
                AuthState.auth_error,
                icon="triangle_alert",
                color_scheme="red",
                role="alert",
            ),
        ),
        rx.input(
            placeholder="Username",
            on_change=AuthState.set_username,
        ),
        rx.input(
            placeholder="Password",
            type="password",
            on_change=AuthState.set_password,
        ),
        rx.button(
            "Login",
            on_click=AuthState.login,
            width="100%",
        ),
        rx.link("Don't have an account? Register here", href="/register"),
        spacing="4",
        width="100%",
        max_width="400px",
    )

def login_page():
    """Login page component."""
    return rx.vstack(
        auth_navbar(),
        rx.center(
            login_form(),
            height="80vh",
        ),
    )```

## `todo_list_persistente/pages/register.py`

```python
"""Registration page."""
import reflex as rx
from ..auth.state import AuthState
from ..auth.components import auth_navbar

def register_form():
    """Registration form component."""
    return rx.vstack(
        rx.heading("Register", size="7"),
        rx.cond(
            AuthState.auth_error != "",
            rx.callout(
                AuthState.auth_error,
                icon="alert_triangle",
                color_scheme="red",
                role="alert",
            ),
        ),
        rx.input(
            placeholder="Username",
            on_change=AuthState.set_username,
        ),
        rx.input(
            placeholder="Email",
            type="email",
            on_change=AuthState.set_email,
        ),
        rx.input(
            placeholder="Password",
            type="password",
            on_change=AuthState.set_password,
        ),
        rx.input(
            placeholder="Confirm Password",
            type="password",
            on_change=AuthState.set_confirm_password,
        ),
        rx.button(
            "Register",
            on_click=AuthState.register,
            width="100%",
        ),
        rx.link("Already have an account? Login here", href="/login"),
        spacing="4",
        width="100%",
        max_width="400px",
    )

def register_page():
    """Registration page component."""
    return rx.vstack(
        auth_navbar(),
        rx.center(
            register_form(),
            height="80vh",
        ),
    )```

## `todo_list_persistente/todo/__init__.py`

```python
```

## `todo_list_persistente/todo/components.py`

```python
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
    )```

## `todo_list_persistente/todo/state.py`

```python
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
            self.get_todos()```

