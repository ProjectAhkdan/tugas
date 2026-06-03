"""
PharmaCare - Pharmacy Management System
Sistem Manajemen Apotek dengan Python & CustomTkinter

Cara menjalankan:
1. Install dependencies: pip install customtkinter
2. Jalankan aplikasi: python main.py

Login credentials:
- Admin: admin / admin123
- Apoteker: apoteker / apotek123
- Pasien: budi / budi123 atau siti / siti123
"""

import customtkinter as ctk
from config.theme import *
from database.dummy_data import DummyDatabase
from auth.auth_manager import AuthManager
from views.login_view import LoginView
from views.admin.admin_shell import AdminShell
from views.pasien.pasien_shell import PasienShell

class PharmaCareApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.title("PharmaCare - Sistem Manajemen Apotek")
        self.geometry("1280x800")
        
        # Center window
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - 1280) // 2
        y = (screen_height - 800) // 2
        self.geometry(f"1280x800+{x}+{y}")
        
        # Theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        self.configure(fg_color=BG_APP)
        
        # Initialize database and auth
        self.db = DummyDatabase()
        self.auth_manager = AuthManager(self.db)
        
        # Current view
        self.current_view = None
        
        # Show login
        self.show_login()
    
    def show_login(self):
        """Display login view"""
        if self.current_view:
            self.current_view.destroy()
        
        self.current_view = LoginView(self, self.auth_manager, self.on_login_success)
        self.current_view.pack(fill="both", expand=True)
    
    def on_login_success(self, user):
        """Handle successful login and route to appropriate view"""
        if self.current_view:
            self.current_view.destroy()
        
        if self.auth_manager.is_admin():
            # Show admin shell
            self.current_view = AdminShell(self, self.db, self.auth_manager, self.on_logout)
        elif self.auth_manager.is_pasien():
            # Show pasien shell
            self.current_view = PasienShell(self, self.db, self.auth_manager, self.on_logout)
        
        self.current_view.pack(fill="both", expand=True)
    
    def on_logout(self):
        """Handle logout"""
        self.auth_manager.logout()
        self.show_login()

def main():
    """Main entry point"""
    app = PharmaCareApp()
    app.mainloop()

if __name__ == "__main__":
    main()
