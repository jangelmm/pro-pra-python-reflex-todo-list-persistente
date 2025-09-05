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
            return rx.redirect("/login")