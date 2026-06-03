import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.stat_card import StatCard

class BerandaView(ctk.CTkFrame):
    def __init__(self, parent, db, shell):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.shell = shell
        
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True)
        
        # Welcome
        welcome_card = GlassCard(scroll)
        welcome_card.pack(fill="x", pady=(0, 20))
        
        user = self.shell.auth_manager.get_current_user()
        
        ctk.CTkLabel(welcome_card.inner, text=f"Selamat Datang, {user['nama']}! 👋", font=("Segoe UI", 24, "bold"), text_color=TEXT_PRIMARY).pack(anchor="w", pady=(0, 5))
        ctk.CTkLabel(welcome_card.inner, text="Kelola kesehatan Anda dengan mudah", font=("Segoe UI", 13), text_color=TEXT_SECONDARY).pack(anchor="w")
        
        # Stats
        stats_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        stats_frame.pack(fill="x", pady=(0, 20))
        stats_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        pasien_id = user["id"]
        transaksi_count = len(self.db.get_transaksi_by_pasien(pasien_id))
        resep_aktif = len([r for r in self.db.get_resep_by_pasien(pasien_id) if r["status"] != "Selesai"])
        
        StatCard(stats_frame, "Total Pesanan", transaksi_count, ACCENT_TEAL, "🛒").grid(row=0, column=0, padx=5, sticky="ew")
        StatCard(stats_frame, "Resep Aktif", resep_aktif, ACCENT_CYAN, "📋").grid(row=0, column=1, padx=5, sticky="ew")
        StatCard(stats_frame, "Poin Reward", 350, ACCENT_AMBER, "⭐").grid(row=0, column=2, padx=5, sticky="ew")
        
        # Info banner
        banner_card = GlassCard(scroll, title="📢 Informasi Apotek")
        banner_card.pack(fill="x", pady=(0, 20))
        
        settings = self.db.settings
        
        info_frame = ctk.CTkFrame(banner_card.inner, fg_color="#1e1e2e", corner_radius=RADIUS_MD)
        info_frame.pack(fill="x", pady=10)
        
        info_text = f"""
🏥 {settings['nama_apotek']}
📍 {settings['alamat']}
📞 {settings['telp']}
⏰ Buka: {settings['jam_buka']}

🎉 Promo Spesial: Diskon 10% untuk pembelian di atas Rp 100.000!
        """.strip()
        
        ctk.CTkLabel(info_frame, text=info_text, text_color=TEXT_PRIMARY, font=("Segoe UI", 11), justify="left").pack(anchor="w", padx=20, pady=15)
        
        # Shortcuts
        shortcut_card = GlassCard(scroll, title="⚡ Menu Cepat")
        shortcut_card.pack(fill="x")
        
        btn_frame = ctk.CTkFrame(shortcut_card.inner, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10)
        
        btn1 = ctk.CTkButton(btn_frame, text="📦 Lihat Katalog", height=40, command=lambda: self.shell.navigate("katalog"))
        make_button_primary(btn1)
        btn1.pack(side="left", padx=5, fill="x", expand=True)
        
        btn2 = ctk.CTkButton(btn_frame, text="🛒 Keranjang", height=40, command=lambda: self.shell.navigate("keranjang"))
        make_button_ghost(btn2)
        btn2.pack(side="left", padx=5, fill="x", expand=True)
        
        btn3 = ctk.CTkButton(btn_frame, text="📋 Resep Saya", height=40, command=lambda: self.shell.navigate("resep"))
        make_button_ghost(btn3)
        btn3.pack(side="left", padx=5, fill="x", expand=True)
