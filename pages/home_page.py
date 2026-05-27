import customtkinter as ctk
from pages.upload_page import UploadPage


class HomePage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.create_widgets()
        
    def create_widgets(self):
        """Create home page UI"""
        # Header frame
        header_frame = ctk.CTkFrame(self, fg_color="#1a1a1a")
        header_frame.pack(fill="x", padx=20, pady=20)
        
        # Title
        title_label = ctk.CTkLabel(
            header_frame,
            text="S3 File Manager",
            font=("Arial", 24, "bold")
        )
        title_label.pack(side="left", anchor="w")
        
        # Profile button (will be on the right)
        self.profile_button = ctk.CTkButton(
            header_frame,
            text="",
            width=40,
            height=40,
            font=("Arial", 16, "bold"),
            command=self.show_profile,
            fg_color="#3498db",
            hover_color="#2980b9"
        )
        self.profile_button.pack(side="right")
        
        # Separator
        separator = ctk.CTkFrame(self, fg_color="#333333", height=2)
        separator.pack(fill="x", padx=0, pady=(0, 20))
        
        # Main content area
        content_frame = ctk.CTkFrame(self)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Welcome message
        welcome_label = ctk.CTkLabel(
            content_frame,
            text="Welcome to S3 File Manager",
            font=("Arial", 20, "bold")
        )
        welcome_label.pack(pady=20)
        
        # Description
        desc_label = ctk.CTkLabel(
            content_frame,
            text="Upload your files to Amazon S3",
            font=("Arial", 14),
            text_color="#AAAAAA"
        )
        desc_label.pack(pady=10)
        
        # Upload options label
        options_label = ctk.CTkLabel(
            content_frame,
            text="Select Upload Option:",
            font=("Arial", 14, "bold"),
            text_color="#FFFFFF"
        )
        options_label.pack(pady=(40, 20))
        
        # Buttons container frame
        buttons_frame = ctk.CTkFrame(content_frame)
        buttons_frame.pack(pady=10)
        
        # Upload one XL file button
        upload_one_button = ctk.CTkButton(
            buttons_frame,
            text="📄 Upload One XL File",
            width=220,
            height=50,
            font=("Arial", 14, "bold"),
            command=self.go_to_upload_single,
            fg_color="#3498db",
            hover_color="#2980b9"
        )
        upload_one_button.pack(pady=10)
        
        # Upload multiple XL files button
        upload_multiple_button = ctk.CTkButton(
            buttons_frame,
            text="📁 Upload Multiple XL Files",
            width=220,
            height=50,
            font=("Arial", 14, "bold"),
            command=self.go_to_upload_multiple,
            fg_color="#27ae60",
            hover_color="#229954"
        )
        upload_multiple_button.pack(pady=10)
        
        # Profile details frame (initially hidden)
        self.profile_frame = ctk.CTkFrame(self, fg_color="#2a2a2a")
        self.profile_frame_visible = False
        
    def update_page(self, **kwargs):
        """Update page with user data"""
        email = self.controller.user_data.get('email', '')
        if email:
            first_letter = email[0].upper()
            self.profile_button.configure(text=first_letter)
    
    def show_profile(self):
        """Show/hide profile details"""
        if self.profile_frame_visible:
            self.profile_frame.pack_forget()
            self.profile_frame_visible = False
        else:
            # Clear previous widgets
            for widget in self.profile_frame.winfo_children():
                widget.destroy()
            
            email = self.controller.user_data.get('email', '')
            
            # Profile header
            profile_header = ctk.CTkLabel(
                self.profile_frame,
                text="User Profile",
                font=("Arial", 14, "bold")
            )
            profile_header.pack(pady=10, padx=10)
            
            # Email display
            email_display = ctk.CTkLabel(
                self.profile_frame,
                text=f"Email: {email}",
                font=("Arial", 12)
            )
            email_display.pack(pady=5, padx=10)
            
            # Logout button
            logout_button = ctk.CTkButton(
                self.profile_frame,
                text="Logout",
                width=150,
                height=30,
                font=("Arial", 11),
                command=self.logout
            )
            logout_button.pack(pady=10, padx=10)
            
            self.profile_frame.pack(side="top", fill="x", padx=20, pady=(0, 10))
            self.profile_frame_visible = True
    
    def go_to_upload_single(self):
        """Navigate to upload page for single file"""
        self.controller.show_frame(UploadPage, mode="single")
    
    def go_to_upload_multiple(self):
        """Navigate to upload page for multiple files"""
        self.controller.show_frame(UploadPage, mode="multiple")
    
    def logout(self):
        """Logout user"""
        from pages.login_page import LoginPage
        self.controller.user_data = {}
        self.profile_frame.pack_forget()
        self.profile_frame_visible = False
        self.controller.show_frame(LoginPage)
