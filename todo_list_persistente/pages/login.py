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
    )