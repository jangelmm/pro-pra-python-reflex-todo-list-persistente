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
)