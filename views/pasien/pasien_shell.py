import customtkinter as ctk
from config.theme import *
from components.sidebar_button import SidebarButton
from views.pasien.beranda_view import BerandaView
from views.pasien.katalog_view import KatalogView
from views.pasien.keranjang_view import KeranjangView
from views.pasien.riwayat_view import RiwayatView
from views.pasien.resep_pasien_view import ResepPasienView
from views.pasien.profil_view import ProfilView

class PasienShell(ctk.CTkFrame):
    def __init__(self, parent, db, auth_manager, on_logout):
        super().__init__(parent, fg_color=BG_APP)
        self.db = db
        self.auth_manager = auth_manager
        self.on_logout = on_logout
        self.keranjang = []
        
        # Sidebar
        sidebar = ctk.CTkFrame(self, fg_color="#0d0d15", width=SIDEBAR_WIDTH, corner_radius=0)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        
        # Logo
        logo = ctk.CTkLabel(sidebar, text="💊 PharmaCare", font=("Segoe UI", 16, "bold"), text_color=ACCENT_TEAL)
        logo.pack(pady=(30, 10))
        
        user_name = self.auth_manager.get_current_user()["nama"]
        user_label = ctk.CTkLabel(sidebar, text=f"👤 {user_name}", font=("Segoe UI", 10), text_color=TEXT_MUTED)
        user_label.pack(pady=(0, 30))
        
        # Menu buttons
        menu_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        menu_frame.pack(fill="both", expand=True, padx=15)
        
        self.menu_buttons = {}
        menus = [
            ("Beranda", "🏠", "beranda"),
            ("Katalog", "📦", "katalog"),
            ("Keranjang", "🛒", "keranjang"),
            ("Riwayat", "📜", "riwayat"),
            ("Resep Saya", "📋", "resep"),
            ("Profil", "👤", "profil")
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
        
        self.header_title = ctk.CTkLabel(self.header, text="Beranda", font=("Segoe UI", 18, "bold"), text_color=TEXT_PRIMARY)
        self.header_title.pack(side="left", padx=30, pady=15)
        
        # Content frame
        self.content_frame = ctk.CTkFrame(content_container, fg_color="transparent")
        self.content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Initialize all views
        self.frames = {}
        self.frames["beranda"] = BerandaView(self.content_frame, db, self)
        self.frames["katalog"] = KatalogView(self.content_frame, db, self)
        self.frames["keranjang"] = KeranjangView(self.content_frame, db, self)
        self.frames["riwayat"] = RiwayatView(self.content_frame, db, auth_manager)
        self.frames["resep"] = ResepPasienView(self.content_frame, db, auth_manager)
        self.frames["profil"] = ProfilView(self.content_frame, db, auth_manager, on_logout)
        
        for frame in self.frames.values():
            frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        self.navigate("beranda")
    
    def navigate(self, page_name):
        titles = {
            "beranda": "Beranda",
            "katalog": "Katalog Obat",
            "keranjang": "Keranjang Belanja",
            "riwayat": "Riwayat Transaksi",
            "resep": "Resep Digital",
            "profil": "Profil Saya"
        }
        
        self.header_title.configure(text=titles.get(page_name, page_name))
        
        for name, frame in self.frames.items():
            if name == page_name:
                frame.lift()
                if hasattr(frame, 'refresh'):
                    frame.refresh()
        
        for name, btn in self.menu_buttons.items():
            btn.set_active(name == page_name)
    
    def add_to_keranjang(self, obat, qty=1):
        for item in self.keranjang:
            if item["obat"]["id"] == obat["id"]:
                item["qty"] += qty
                return
        self.keranjang.append({"obat": obat, "qty": qty})
