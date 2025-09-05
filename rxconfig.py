import reflex as rx

config = rx.Config(
    app_name="todo_list_persistente",  # Cambiado de "todo_list_persistence"
    db_url="sqlite:///reflex.db",
)