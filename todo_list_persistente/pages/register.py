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
    )