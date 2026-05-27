import customtkinter as ctk
from pages.home_page import HomePage
import re


class LoginPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.create_widgets()
        
    def create_widgets(self):
        """Create login page UI"""
        # Main container
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(expand=True)
        
        # Title
        title_label = ctk.CTkLabel(
            main_frame,
            text="S3 File Manager",
            font=("Arial", 32, "bold")
        )
        title_label.pack(pady=20)
        
        subtitle_label = ctk.CTkLabel(
            main_frame,
            text="Sign In",
            font=("Arial", 18, "bold")
        )
        subtitle_label.pack(pady=10)
        
        # Form frame
        form_frame = ctk.CTkFrame(main_frame)
        form_frame.pack(pady=30, padx=40)
        
        # Email label and entry
        email_label = ctk.CTkLabel(
            form_frame,
            text="Email:",
            font=("Arial", 14, "bold"),
            text_color="#FFFFFF"
        )
        email_label.pack(anchor="w", pady=(0, 5))
        
        self.email_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Enter your email",
            width=350,
            height=40,
            font=("Arial", 13)
        )
        self.email_entry.pack(pady=(0, 20))
        
        # Password label and entry
        password_label = ctk.CTkLabel(
            form_frame,
            text="Password:",
            font=("Arial", 14, "bold"),
            text_color="#FFFFFF"
        )
        password_label.pack(anchor="w", pady=(0, 5))
        
        self.password_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="Enter your password",
            width=350,
            height=40,
            font=("Arial", 13),
            show="*"
        )
        self.password_entry.pack(pady=(0, 30))
        
        # Error message label
        self.error_label = ctk.CTkLabel(
            form_frame,
            text="",
            font=("Arial", 12),
            text_color="#FF6B6B"
        )
        self.error_label.pack(pady=(0, 10))
        
        # Login button
        login_button = ctk.CTkButton(
            form_frame,
            text="Login",
            width=350,
            height=40,
            font=("Arial", 14, "bold"),
            command=self.login
        )
        login_button.pack()
        
    def validate_email(self, email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def login(self):
        """Handle login"""
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        
        # Clear previous error
        self.error_label.configure(text="")
        
        # Validation
        if not email:
            self.error_label.configure(text="Email is required")
            return
            
        if not password:
            self.error_label.configure(text="Password is required")
            return
            
        if not self.validate_email(email):
            self.error_label.configure(text="Invalid email format")
            return
            
        if len(password) < 6:
            self.error_label.configure(text="Password must be at least 6 characters")
            return
        
        # Store user data and navigate to home page
        self.controller.set_user_data(email)
        self.controller.show_frame(HomePage)
