import customtkinter as ctk
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.upload_page import UploadPage
import tkinter as tk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("S3 File Manager")
        self.geometry("900x700")
        self.resizable(False, False)
        self.user_data = {}
        
        # Container frame
        self.container = ctk.CTkFrame(self)
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        self.show_frame(LoginPage)
        
    def show_frame(self, cont, **kwargs):
        """Switch between frames"""
        if cont in self.frames:
            frame = self.frames[cont]
        else:
            frame = cont(self.container, self)
            self.frames[cont] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        frame.tkraise()
        if hasattr(frame, 'update_page'):
            frame.update_page(**kwargs)
            
    def set_user_data(self, email):
        """Store user data"""
        self.user_data['email'] = email
        

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
