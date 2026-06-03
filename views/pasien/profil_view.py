import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard

class ProfilView(ctk.CTkFrame):
    def __init__(self, parent, db, auth_manager, on_logout):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.auth_manager = auth_manager
        self.on_logout = on_logout
        
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True)
        
        # Profile info
        profile_card = GlassCard(scroll, title="👤 Informasi Profil")
        profile_card.pack(fill="x", pady=(0, 20))
        
        user = self.auth_manager.get_current_user()
        
        info = [
            ("ID Pasien", user["id"]),
            ("Nama Lengkap", user["nama"]),
            ("Usia", f"{user.get('usia', '-')} tahun"),
            ("No Telepon", user.get("telp", "-")),
            ("Alamat", user.get("alamat", "-")),
            ("Alergi", user.get("alergi", "-"))
        ]
        
        for label, value in info:
            frame = ctk.CTkFrame(profile_card.inner, fg_color="#1e1e2e", corner_radius=RADIUS_SM)
            frame.pack(fill="x", pady=5)
            
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", padx=15, pady=10)
            
            ctk.CTkLabel(row, text=label, text_color=TEXT_SECONDARY, font=("Segoe UI", 11), width=120, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=str(value), text_color=TEXT_PRIMARY, font=("Segoe UI", 12, "bold"), anchor="w", wraplength=400, justify="left").pack(side="left", padx=10)
        
        # Edit button
        edit_btn = ctk.CTkButton(profile_card.inner, text="✏️ Edit Profil", height=36, command=self.edit_profile)
        make_button_ghost(edit_btn)
        edit_btn.pack(pady=(10, 0))
        
        self.edit_msg = ctk.CTkLabel(profile_card.inner, text="", text_color=ACCENT_TEAL, font=("Segoe UI", 10))
        self.edit_msg.pack(pady=5)
        
        # Stats card
        stats_card = GlassCard(scroll, title="📊 Statistik Anda")
        stats_card.pack(fill="x", pady=(0, 20))
        
        stats_frame = ctk.CTkFrame(stats_card.inner, fg_color="#1e1e2e", corner_radius=RADIUS_MD)
        stats_frame.pack(fill="x", pady=10)
        
        pasien_id = user["id"]
        transaksi_count = len(self.db.get_transaksi_by_pasien(pasien_id))
        resep_count = len(self.db.get_resep_by_pasien(pasien_id))
        
        total_spent = sum(t["total"] for t in self.db.get_transaksi_by_pasien(pasien_id))
        
        stats = [
            ("Total Transaksi", transaksi_count),
            ("Total Resep", resep_count),
            ("Total Pembelian", f"Rp {total_spent:,}"),
            ("Poin Reward", 350)
        ]
        
        for label, value in stats:
            row = ctk.CTkFrame(stats_frame, fg_color="transparent")
            row.pack(fill="x", padx=15, pady=8)
            ctk.CTkLabel(row, text=label, text_color=TEXT_SECONDARY, font=("Segoe UI", 11), width=150, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=str(value), text_color=ACCENT_TEAL, font=("Segoe UI", 14, "bold"), anchor="w").pack(side="left", padx=10)
        
        # Logout button
        logout_card = GlassCard(scroll)
        logout_card.pack(fill="x")
        
        logout_btn = ctk.CTkButton(logout_card.inner, text="🚪 Logout", height=40, command=self.on_logout)
        make_button_danger(logout_btn)
        logout_btn.pack(fill="x")
    
    def edit_profile(self):
        # Simulasi edit
        self.edit_msg.configure(text="✅ Fitur edit profil (simulasi)")
