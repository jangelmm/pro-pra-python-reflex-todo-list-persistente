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
    )