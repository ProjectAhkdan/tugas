import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard

class SettingsView(ctk.CTkFrame):
    def __init__(self, parent, db, auth_manager):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.auth_manager = auth_manager
        
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True)
        
        # Profil Admin
        profile_card = GlassCard(scroll, title="👤 Profil Pengguna")
        profile_card.pack(fill="x", pady=(0, 20))
        
        user = self.auth_manager.get_current_user()
        
        info_frame = ctk.CTkFrame(profile_card.inner, fg_color="#1e1e2e", corner_radius=RADIUS_MD)
        info_frame.pack(fill="x", pady=10)
        
        info = [
            ("Username", user["username"]),
            ("Nama", user["nama"]),
            ("Role", user["role"].upper())
        ]
        
        for label, value in info:
            row = ctk.CTkFrame(info_frame, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=8)
            ctk.CTkLabel(row, text=label, text_color=TEXT_SECONDARY, font=("Segoe UI", 11), width=100, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=value, text_color=TEXT_PRIMARY, font=("Segoe UI", 12, "bold"), anchor="w").pack(side="left", padx=20)
        
        # Ubah Password
        password_card = GlassCard(scroll, title="🔒 Ubah Password")
        password_card.pack(fill="x", pady=(0, 20))
        
        form_frame = ctk.CTkFrame(password_card.inner, fg_color="transparent")
        form_frame.pack(fill="x", pady=10)
        
        ctk.CTkLabel(form_frame, text="Password Lama:", text_color=TEXT_PRIMARY, anchor="w").pack(anchor="w", pady=(5, 2))
        self.old_pass_entry = ctk.CTkEntry(form_frame, show="•", height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
        self.old_pass_entry.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(form_frame, text="Password Baru:", text_color=TEXT_PRIMARY, anchor="w").pack(anchor="w", pady=(5, 2))
        self.new_pass_entry = ctk.CTkEntry(form_frame, show="•", height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
        self.new_pass_entry.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(form_frame, text="Konfirmasi Password:", text_color=TEXT_PRIMARY, anchor="w").pack(anchor="w", pady=(5, 2))
        self.confirm_pass_entry = ctk.CTkEntry(form_frame, show="•", height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
        self.confirm_pass_entry.pack(fill="x", pady=(0, 10))
        
        self.pass_msg = ctk.CTkLabel(form_frame, text="", text_color=ACCENT_RED, font=("Segoe UI", 10))
        self.pass_msg.pack(anchor="w", pady=5)
        
        change_btn = ctk.CTkButton(form_frame, text="Ubah Password", height=36, command=self.change_password)
        make_button_primary(change_btn)
        change_btn.pack(anchor="w", pady=(5, 0))
        
        # Info Apotek
        apotek_card = GlassCard(scroll, title="🏥 Informasi Apotek")
        apotek_card.pack(fill="x", pady=(0, 20))
        
        settings = self.db.settings
        
        apotek_form = ctk.CTkFrame(apotek_card.inner, fg_color="transparent")
        apotek_form.pack(fill="x", pady=10)
        
        fields = [
            ("Nama Apotek", settings["nama_apotek"]),
            ("Alamat", settings["alamat"]),
            ("Telepon", settings["telp"]),
            ("Jam Buka", settings["jam_buka"]),
            ("Email", settings["email"])
        ]
        
        self.apotek_entries = {}
        
        for label, value in fields:
            ctk.CTkLabel(apotek_form, text=f"{label}:", text_color=TEXT_PRIMARY, anchor="w").pack(anchor="w", pady=(5, 2))
            entry = ctk.CTkEntry(apotek_form, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
            entry.insert(0, value)
            entry.pack(fill="x", pady=(0, 10))
            self.apotek_entries[label] = entry
        
        save_btn = ctk.CTkButton(apotek_form, text="💾 Simpan Perubahan", height=36, command=self.save_apotek_info)
        make_button_primary(save_btn)
        save_btn.pack(anchor="w", pady=(5, 0))
        
        self.apotek_msg = ctk.CTkLabel(apotek_form, text="", text_color=ACCENT_TEAL, font=("Segoe UI", 10))
        self.apotek_msg.pack(anchor="w", pady=5)
    
    def change_password(self):
        old = self.old_pass_entry.get()
        new = self.new_pass_entry.get()
        confirm = self.confirm_pass_entry.get()
        
        if not old or not new or not confirm:
            self.pass_msg.configure(text="Semua field harus diisi", text_color=ACCENT_RED)
            return
        
        if new != confirm:
            self.pass_msg.configure(text="Password baru tidak cocok", text_color=ACCENT_RED)
            return
        
        if len(new) < 6:
            self.pass_msg.configure(text="Password minimal 6 karakter", text_color=ACCENT_RED)
            return
        
        # Simulasi berhasil
        self.pass_msg.configure(text="✅ Password berhasil diubah (simulasi)", text_color=ACCENT_TEAL)
        self.old_pass_entry.delete(0, "end")
        self.new_pass_entry.delete(0, "end")
        self.confirm_pass_entry.delete(0, "end")
    
    def save_apotek_info(self):
        # Simulasi save
        for label, entry in self.apotek_entries.items():
            value = entry.get()
            # Update would go here
        
        self.apotek_msg.configure(text="✅ Informasi berhasil disimpan (simulasi)")
