import customtkinter as ctk
from config.theme import *
from components.sidebar_button import SidebarButton
from views.admin.dashboard_view import DashboardView
from views.admin.obat_view import ObatView
from views.admin.transaksi_view import TransaksiView
from views.admin.resep_view import ResepView
from views.admin.pasien_view import PasienView
from views.admin.laporan_view import LaporanView
from views.admin.settings_view import SettingsView

class AdminShell(ctk.CTkFrame):
    def __init__(self, parent, db, auth_manager, on_logout):
        super().__init__(parent, fg_color=BG_APP)
        self.db = db
        self.auth_manager = auth_manager
        self.on_logout = on_logout
        
        # Sidebar
        sidebar = ctk.CTkFrame(self, fg_color="#0d0d15", width=SIDEBAR_WIDTH, corner_radius=0)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        
        # Logo
        logo = ctk.CTkLabel(sidebar, text="💊 PharmaCare", font=("Segoe UI", 16, "bold"), text_color=ACCENT_TEAL)
        logo.pack(pady=(30, 40), padx=20)
        
        # Menu buttons
        menu_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        menu_frame.pack(fill="both", expand=True, padx=15)
        
        self.menu_buttons = {}
        menus = [
            ("Dashboard", "📊", "dashboard"),
            ("Obat", "💊", "obat"),
            ("Transaksi", "🛒", "transaksi"),
            ("Resep", "📋", "resep"),
            ("Pasien", "👥", "pasien"),
            ("Laporan", "📈", "laporan"),
            ("Pengaturan", "⚙️", "settings")
        ]
        
        for text, icon, page in menus:
            btn = SidebarButton(menu_frame, text=text, icon_char=icon, command=lambda p=page: self.navigate(p))
            btn.pack(fill="x", pady=2)
            self.menu_buttons[page] = btn
        
        # Logout button
        logout_btn = ctk.CTkButton(sidebar, text="  🚪  Logout", fg_color="transparent", text_color=TEXT_MUTED, hover_color=BG_CARD_HOVER, anchor="w", command=on_logout)
        logout_btn.pack(side="bottom", fill="x", padx=15, pady=20)
        
        # Content area
        content_container = ctk.CTkFrame(self, fg_color=BG_APP)
        content_container.pack(side="left", fill="both", expand=True)
        
        # Header
        self.header = ctk.CTkFrame(content_container, fg_color=BG_CARD, height=HEADER_HEIGHT, corner_radius=0)
        self.header.pack(fill="x", padx=0, pady=0)
        
        self.header_title = ctk.CTkLabel(self.header, text="Dashboard", font=("Segoe UI", 18, "bold"), text_color=TEXT_PRIMARY)
        self.header_title.pack(side="left", padx=30, pady=15)
        
        user_name = self.auth_manager.get_current_user()["nama"]
        user_label = ctk.CTkLabel(self.header, text=f"👤 {user_name}", font=("Segoe UI", 12), text_color=TEXT_SECONDARY)
        user_label.pack(side="right", padx=30)
        
        # Content frame
        self.content_frame = ctk.CTkFrame(content_container, fg_color="transparent")
        self.content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Initialize all views
        self.frames = {}
        self.frames["dashboard"] = DashboardView(self.content_frame, db, self)
        self.frames["obat"] = ObatView(self.content_frame, db)
        self.frames["transaksi"] = TransaksiView(self.content_frame, db, auth_manager)
        self.frames["resep"] = ResepView(self.content_frame, db)
        self.frames["pasien"] = PasienView(self.content_frame, db)
        self.frames["laporan"] = LaporanView(self.content_frame, db)
        self.frames["settings"] = SettingsView(self.content_frame, db, auth_manager)
        
        for frame in self.frames.values():
            frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        self.navigate("dashboard")
    
    def navigate(self, page_name):
        titles = {
            "dashboard": "Dashboard",
            "obat": "Manajemen Obat",
            "transaksi": "Transaksi / Kasir",
            "resep": "Manajemen Resep",
            "pasien": "Data Pasien",
            "laporan": "Laporan & Statistik",
            "settings": "Pengaturan"
        }
        
        self.header_title.configure(text=titles.get(page_name, page_name))
        
        for name, frame in self.frames.items():
            if name == page_name:
                frame.lift()
                if hasattr(frame, 'refresh'):
                    frame.refresh()
            
        for name, btn in self.menu_buttons.items():
            btn.set_active(name == page_name)
