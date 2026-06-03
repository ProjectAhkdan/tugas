import customtkinter as ctk
from config.theme import *

class LoginView(ctk.CTkFrame):
    def __init__(self, parent, auth_manager, on_success):
        super().__init__(parent, fg_color=BG_APP)
        self.auth_manager = auth_manager
        self.on_success = on_success
        
        # Center container
        center = ctk.CTkFrame(self, fg_color="transparent")
        center.place(relx=0.5, rely=0.5, anchor="center")
        
        # Glass card
        card = ctk.CTkFrame(center, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS, width=400, height=500)
        card.pack_propagate(False)
        card.pack()
        
        # Logo
        logo = ctk.CTkLabel(card, text="PharmaCare", font=("Segoe UI", 36, "bold"), text_color=ACCENT_TEAL)
        logo.pack(pady=(50, 5))
        
        subtitle = ctk.CTkLabel(card, text="Sistem Manajemen Apotek", font=("Segoe UI", 13), text_color=TEXT_SECONDARY)
        subtitle.pack(pady=(0, 40))
        
        # Username
        username_label = ctk.CTkLabel(card, text="Username", font=("Segoe UI", 12), text_color=TEXT_PRIMARY, anchor="w")
        username_label.pack(padx=40, anchor="w")
        
        self.username_entry = ctk.CTkEntry(card, fg_color="#1e1e2e", border_color=BORDER_GLASS, text_color=TEXT_PRIMARY, height=40, font=("Segoe UI", 12))
        self.username_entry.pack(padx=40, pady=(5, 20), fill="x")
        
        # Password
        password_label = ctk.CTkLabel(card, text="Password", font=("Segoe UI", 12), text_color=TEXT_PRIMARY, anchor="w")
        password_label.pack(padx=40, anchor="w")
        
        self.password_entry = ctk.CTkEntry(card, fg_color="#1e1e2e", border_color=BORDER_GLASS, text_color=TEXT_PRIMARY, height=40, font=("Segoe UI", 12), show="•")
        self.password_entry.pack(padx=40, pady=(5, 10), fill="x")
        self.password_entry.bind("<Return>", lambda e: self.on_login())
        
        # Error label
        self.error_label = ctk.CTkLabel(card, text="", text_color=ACCENT_RED, font=("Segoe UI", 10))
        self.error_label.pack(pady=(5, 15))
        
        # Login button
        login_btn = ctk.CTkButton(card, text="Login", height=40, font=("Segoe UI", 14, "bold"), command=self.on_login)
        make_button_primary(login_btn)
        login_btn.pack(padx=40, pady=(10, 20), fill="x")
        
        # Info
        info = ctk.CTkLabel(card, text="admin/admin123 • budi/budi123", font=("Segoe UI", 10), text_color=TEXT_MUTED)
        info.pack(pady=(10, 20))
    
    def on_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            self.error_label.configure(text="Username dan password harus diisi")
            return
        
        user = self.auth_manager.login(username, password)
        
        if user:
            self.on_success(user)
        else:
            self.error_label.configure(text="Username atau password salah")
