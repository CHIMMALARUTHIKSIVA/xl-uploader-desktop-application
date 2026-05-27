import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
import os
from pathlib import Path
from utils.file_uploader import FileUploader


class UploadPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.selected_files = []
        self.uploader = FileUploader()
        self.mode = "multiple"  # Default mode
        self.create_widgets()
        
    def update_page(self, **kwargs):
        """Update page with upload mode and reset view state"""
        self.mode = kwargs.get('mode', 'multiple')
        
        # Update title based on mode
        if self.mode == 'single':
            self.title_label.configure(text="Upload One XL File")
            self.select_button.configure(text="📄 Select One File")
        else:
            self.title_label.configure(text="Upload Multiple XL Files")
            self.select_button.configure(text="📁 Select Multiple Files")
        
        # Reset current selection and state
        self.selected_files = []
        self.clear_selected_files_view()
        self.upload_local_button.configure(state="disabled")
        self.upload_s3_button.configure(state="disabled")
        self.success_label.configure(text="")
        self.progress_label.pack_forget()
        self.progress_bar.pack_forget()
        self.instruction_label.configure(text="After selecting file(s), click Load to Desktop App. Then upload to Amazon S3.")
        
    def clear_selected_files_view(self):
        """Clear the selected file list display"""
        if hasattr(self, 'files_frame'):
            for widget in self.files_frame.winfo_children():
                widget.destroy()
            no_files_label = ctk.CTkLabel(
                self.files_frame,
                text="No files selected",
                font=("Arial", 11),
                text_color="#AAAAAA"
            )
            no_files_label.pack(pady=10)
    
    def create_widgets(self):
        """Create upload page UI"""
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="#1a1a1a")
        header_frame.pack(fill="x", padx=20, pady=20)
        
        back_button = ctk.CTkButton(
            header_frame,
            text="← Back",
            width=80,
            height=35,
            font=("Arial", 12, "bold"),
            command=self.go_back
        )
        back_button.pack(side="left")
        
        self.title_label = ctk.CTkLabel(
            header_frame,
            text="Upload Files",
            font=("Arial", 24, "bold")
        )
        self.title_label.pack(side="left", padx=20)
        
        # Separator
        separator = ctk.CTkFrame(self, fg_color="#333333", height=2)
        separator.pack(fill="x", pady=(0, 20))
        
        # Main content
        content_frame = ctk.CTkFrame(self)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # File selection button
        self.select_button = ctk.CTkButton(
            content_frame,
            text="📂 Select Files",
            width=200,
            height=50,
            font=("Arial", 14, "bold"),
            command=self.select_files
        )
        self.select_button.pack(pady=20)
        
        # Selected files display
        files_label = ctk.CTkLabel(
            content_frame,
            text="Selected Files:",
            font=("Arial", 12, "bold")
        )
        files_label.pack(anchor="w", pady=(20, 10))
        
        # Scrollable frame for file list
        self.files_frame = ctk.CTkScrollableFrame(
            content_frame,
            height=150
        )
        self.files_frame.pack(fill="both", expand=True, pady=(0, 20))
        
        # Instruction label
        self.instruction_label = ctk.CTkLabel(
            content_frame,
            text="After selecting file(s), click Load to Desktop App. Then upload to Amazon S3.",
            font=("Arial", 12),
            text_color="#AAAAAA"
        )
        self.instruction_label.pack(pady=(0, 15))
        
        # Upload to local button
        self.upload_local_button = ctk.CTkButton(
            content_frame,
            text="Load to Desktop App",
            width=220,
            height=40,
            font=("Arial", 12, "bold"),
            command=self.upload_to_app,
            state="disabled"
        )
        
        # Progress bar (initially hidden)
        self.progress_label = ctk.CTkLabel(
            content_frame,
            text="Uploading: 0%",
            font=("Arial", 12),
            text_color="#3498db"
        )
        
        self.progress_bar = ctk.CTkProgressBar(
            content_frame,
            width=400,
            height=25
        )
        
        # Upload to S3 button (initially hidden until local load completes)
        self.upload_s3_button = ctk.CTkButton(
            content_frame,
            text="Upload to Amazon S3",
            width=220,
            height=40,
            font=("Arial", 12, "bold"),
            command=self.upload_to_s3,
            state="disabled",
            fg_color="#27ae60",
            hover_color="#229954"
        )
        
        # Success message label
        self.success_label = ctk.CTkLabel(
            content_frame,
            text="",
            font=("Arial", 12),
            text_color="#27ae60"
        )
        
        # Pack initial local upload button only; S3 button appears after local load
        self.upload_local_button.pack(pady=10)
        
    def select_files(self):
        """Open file selection dialog"""
        if self.mode == 'single':
            # Single file selection with validation
            files = filedialog.askopenfilenames(
                title="Select one file to upload",
                filetypes=[("Excel files", "*.xls *.xlsx"), ("All files", "*.*")]
            )
            
            if files:
                if len(files) > 1:
                    self.show_single_file_error()
                    return
                self.selected_files = list(files)
                self.display_selected_files()
                self.upload_local_button.configure(state="normal")
        else:
            # Multiple file selection
            files = filedialog.askopenfilenames(
                title="Select files to upload",
                filetypes=[("Excel files", "*.xls *.xlsx"), ("All files", "*.*")]
            )
            
            if files:
                self.selected_files = list(files)
                self.display_selected_files()
                self.upload_local_button.configure(state="normal")
    
    def show_single_file_error(self):
        """Show error popup when multiple files selected in single mode"""
        # Create error popup
        error_popup = ctk.CTkToplevel(self)
        error_popup.title("Selection Error")
        error_popup.geometry("400x150")
        error_popup.resizable(False, False)
        
        # Center the popup
        error_popup.transient(self.master)
        error_popup.grab_set()
        
        # Error message frame
        message_frame = ctk.CTkFrame(error_popup, fg_color="#2a2a2a")
        message_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Error icon and message
        icon_label = ctk.CTkLabel(
            message_frame,
            text="⚠️",
            font=("Arial", 32)
        )
        icon_label.pack(pady=(10, 5))
        
        error_msg = ctk.CTkLabel(
            message_frame,
            text="Select Only One File",
            font=("Arial", 16, "bold"),
            text_color="#FF6B6B"
        )
        error_msg.pack(pady=5)
        
        detail_msg = ctk.CTkLabel(
            message_frame,
            text="Please select only one file for upload",
            font=("Arial", 11),
            text_color="#AAAAAA"
        )
        detail_msg.pack(pady=10)
        
        # Button frame at bottom
        button_frame = ctk.CTkFrame(message_frame, fg_color="transparent")
        button_frame.pack(fill="x", pady=(10, 0))
        
        # OK button at bottom-left
        ok_button = ctk.CTkButton(
            button_frame,
            text="OK",
            width=80,
            height=30,
            font=("Arial", 11, "bold"),
            fg_color="#3498db",
            hover_color="#2980b9",
            command=error_popup.destroy
        )
        ok_button.pack(side="left", padx=5)
        ok_button.focus()
    
    def display_selected_files(self):
        """Display selected files in the frame"""
        # Clear previous widgets
        for widget in self.files_frame.winfo_children():
            widget.destroy()
        
        if not self.selected_files:
            no_files_label = ctk.CTkLabel(
                self.files_frame,
                text="No files selected",
                font=("Arial", 11),
                text_color="#AAAAAA"
            )
            no_files_label.pack(pady=10)
            return
        
        for file_path in self.selected_files:
            file_name = Path(file_path).name
            file_size = os.path.getsize(file_path) / (1024 * 1024)  # Convert to MB
            
            file_item = ctk.CTkLabel(
                self.files_frame,
                text=f"📄 {file_name} ({file_size:.2f} MB)",
                font=("Arial", 11),
                text_color="#AAAAAA"
            )
            file_item.pack(anchor="w", pady=5, padx=10)
    
    def upload_to_app(self):
        """Upload files to application (simulate)"""
        if not self.selected_files:
            messagebox.showwarning("Warning", "No files selected")
            return
        
        # Show progress bar
        self.upload_local_button.pack_forget()
        self.progress_label.pack(pady=10)
        self.progress_bar.pack(pady=10)
        
        # Run upload in separate thread
        thread = threading.Thread(target=self._simulate_upload)
        thread.daemon = True
        thread.start()
    
    def _simulate_upload(self):
        """Simulate file upload process"""
        import time
        
        total_files = len(self.selected_files)
        
        for i, file_path in enumerate(self.selected_files):
            file_size = os.path.getsize(file_path)
            chunks = 10
            chunk_size = file_size // chunks
            
            for chunk in range(chunks):
                # Simulate upload progress
                progress = ((i + chunk / chunks) / total_files) * 100
                self.after(100, self._update_progress, progress)
                time.sleep(0.2)
        
        # Complete
        self.after(0, self._upload_complete)
    
    def _update_progress(self, value):
        """Update progress bar"""
        self.progress_label.configure(text=f"Uploading: {int(value)}%")
        self.progress_bar.set(value / 100)
    
    def _upload_complete(self):
        """Handle upload completion"""
        self.progress_label.pack_forget()
        self.progress_bar.pack_forget()
        
        # Show S3 upload button
        self.upload_s3_button.configure(state="normal")
        self.upload_s3_button.pack(pady=10)
        
        # Show success message
        self.success_label.configure(text="✓ Files loaded successfully!")
        self.success_label.pack(pady=10)
    
    def upload_to_s3(self):
        """Upload files to Amazon S3"""
        email = self.controller.user_data.get('email', '')
        user_folder = email.split('@')[0]
        
        # Show progress
        self.upload_s3_button.pack_forget()
        self.success_label.pack_forget()
        
        self.progress_label.configure(text="Uploading to S3: 0%")
        self.progress_label.pack(pady=10)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=10)
        
        # Run S3 upload in separate thread
        thread = threading.Thread(
            target=self._upload_to_s3_thread,
            args=(user_folder,)
        )
        thread.daemon = True
        thread.start()
    
    def _upload_to_s3_thread(self, user_folder):
        """Upload files to S3 in separate thread"""
        try:
            self.uploader.upload_files_to_s3(
                self.selected_files,
                user_folder,
                self._s3_progress_callback
            )
            self.after(0, self._s3_upload_complete)
        except Exception as e:
            self.after(0, self.show_upload_error)
    
    def _s3_progress_callback(self, progress):
        """Callback for S3 upload progress"""
        self.after(0, lambda: self._update_s3_progress(progress))
    
    def _update_s3_progress(self, value):
        """Update S3 progress bar"""
        self.progress_label.configure(text=f"Uploading to S3: {int(value)}%")
        self.progress_bar.set(value / 100)
    
    def _s3_upload_complete(self):
        """Handle S3 upload completion"""
        self.progress_label.pack_forget()
        self.progress_bar.pack_forget()
        
        # Show success popup
        success_popup = ctk.CTkToplevel(self)
        success_popup.title("Upload Successful")
        success_popup.geometry("420x160")
        success_popup.resizable(False, False)
        success_popup.transient(self.master)
        success_popup.grab_set()
        
        message_frame = ctk.CTkFrame(success_popup, fg_color="#2a2a2a")
        message_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        icon_label = ctk.CTkLabel(
            message_frame,
            text="✅",
            font=("Arial", 32)
        )
        icon_label.pack(pady=(10, 5))
        
        success_msg = ctk.CTkLabel(
            message_frame,
            text="Files successfully uploaded to Amazon S3!",
            font=("Arial", 16, "bold"),
            text_color="#27ae60"
        )
        success_msg.pack(pady=5)
        
        detail_msg = ctk.CTkLabel(
            message_frame,
            text="The upload completed successfully. Click OK to select new files.",
            font=("Arial", 11),
            text_color="#AAAAAA"
        )
        detail_msg.pack(pady=10)
        
        button_frame = ctk.CTkFrame(message_frame, fg_color="transparent")
        button_frame.pack(fill="x", pady=(10, 0))
        
        ok_button = ctk.CTkButton(
            button_frame,
            text="OK",
            width=80,
            height=30,
            font=("Arial", 11, "bold"),
            fg_color="#3498db",
            hover_color="#2980b9",
            command=lambda: self.handle_success_ok(success_popup)
        )
        ok_button.pack(side="left", padx=5)
        ok_button.focus()
    
    def reset_page(self):
        """Reset the upload page"""
        self.selected_files = []
        
        for widget in self.winfo_children():
            widget.destroy()
        
        self.create_widgets()
        self.update_page(mode=self.mode)
    
    def handle_success_ok(self, popup):
        """Handle OK click for successful upload"""
        popup.destroy()
        self.reset_page()
    
    def show_upload_error(self):
        """Show custom error popup for S3 upload failure"""
        # Hide progress bar
        self.progress_label.pack_forget()
        self.progress_bar.pack_forget()
        
        # Create error popup frame
        error_popup = ctk.CTkToplevel(self)
        error_popup.title("Upload Error")
        error_popup.geometry("400x150")
        error_popup.resizable(False, False)
        
        # Center the popup on screen
        error_popup.transient(self.master)
        error_popup.grab_set()
        
        # Error message frame
        message_frame = ctk.CTkFrame(error_popup, fg_color="#2a2a2a")
        message_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Error icon and message
        icon_label = ctk.CTkLabel(
            message_frame,
            text="⚠️",
            font=("Arial", 32)
        )
        icon_label.pack(pady=(10, 5))
        
        error_msg = ctk.CTkLabel(
            message_frame,
            text="Unable to upload",
            font=("Arial", 16, "bold"),
            text_color="#FF6B6B"
        )
        error_msg.pack(pady=5)
        
        detail_msg = ctk.CTkLabel(
            message_frame,
            text="Failed to upload files to Amazon S3.\nClick OK to select files again.",
            font=("Arial", 11),
            text_color="#AAAAAA"
        )
        detail_msg.pack(pady=10)
        
        # Button frame at bottom
        button_frame = ctk.CTkFrame(message_frame, fg_color="transparent")
        button_frame.pack(fill="x", pady=(10, 0))
        
        # OK button at bottom-left
        ok_button = ctk.CTkButton(
            button_frame,
            text="OK",
            width=80,
            height=30,
            font=("Arial", 11, "bold"),
            fg_color="#3498db",
            hover_color="#2980b9",
            command=lambda: self.handle_error_ok(error_popup)
        )
        ok_button.pack(side="left", padx=5)
        
        # Focus on the button
        ok_button.focus()
    
    def handle_error_ok(self, popup):
        """Handle OK button click on error popup"""
        popup.destroy()
        self.reset_page()
        # Stay on UploadPage and start over from file selection
    
    def go_back(self):
        """Go back to home page"""
        from pages.home_page import HomePage
        self.controller.show_frame(HomePage)
