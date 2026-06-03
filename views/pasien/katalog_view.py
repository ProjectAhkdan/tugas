import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from datetime import datetime

class KatalogView(ctk.CTkFrame):
    def __init__(self, parent, db, shell):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.shell = shell
        
        # Toolbar
        toolbar = ctk.CTkFrame(self, fg_color="transparent", height=60)
        toolbar.pack(fill="x", pady=(0, 20))
        
        self.search_entry = ctk.CTkEntry(toolbar, placeholder_text="🔍 Cari obat...", width=300, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
        self.search_entry.pack(side="left", padx=(0, 10))
        self.search_entry.bind("<KeyRelease>", lambda e: self.load_obat())
        
        categories = ["Semua", "Analgesik", "Antibiotik", "Lambung", "Vitamin", "Antihistamin", "Diabetes", "Kardiovaskular", "Herbal", "Antiseptik", "P3K", "Pernapasan"]
        self.filter_combo = ctk.CTkComboBox(toolbar, values=categories, width=150, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS, button_color=ACCENT_TEAL, command=lambda e: self.load_obat())
        self.filter_combo.set("Semua")
        self.filter_combo.pack(side="left")
        
        # Grid container
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True)
        
        self.grid_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        self.grid_frame.pack(fill="both", expand=True)
        
        self.load_obat()
    
    def load_obat(self):
        # Clear grid
        for widget in self.grid_frame.winfo_children():
            widget.destroy()
        
        search = self.search_entry.get().strip()
        kategori = self.filter_combo.get()
        obat_list = self.db.get_all_obat(filter_kategori=kategori if kategori != "Semua" else None, search=search)
        obat_list = [o for o in obat_list if o["stok"] > 0]
        
        # Create grid 3 columns
        for idx, obat in enumerate(obat_list):
            row = idx // 3
            col = idx % 3
            
            card = self.create_obat_card(self.grid_frame, obat)
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Configure grid
        for i in range(3):
            self.grid_frame.grid_columnconfigure(i, weight=1)
    
    def create_obat_card(self, parent, obat):
        card = ctk.CTkFrame(parent, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS, width=250, height=220)
        card.grid_propagate(False)
        
        content = ctk.CTkFrame(card, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Name
        name_label = ctk.CTkLabel(content, text=obat["nama"], font=("Segoe UI", 14, "bold"), text_color=TEXT_PRIMARY, wraplength=220)
        name_label.pack(anchor="w", pady=(0, 5))
        
        # Kategori
        ctk.CTkLabel(content, text=obat["kategori"], font=("Segoe UI", 10), text_color=TEXT_SECONDARY).pack(anchor="w")
        
        # Harga
        ctk.CTkLabel(content, text=f"Rp {obat['harga']:,}", font=("Segoe UI", 18, "bold"), text_color=ACCENT_TEAL).pack(anchor="w", pady=(10, 5))
        
        # Stok
        stok_color = ACCENT_AMBER if obat["stok"] <= 10 else TEXT_SECONDARY
        ctk.CTkLabel(content, text=f"Stok: {obat['stok']} {obat['satuan']}", font=("Segoe UI", 10), text_color=stok_color).pack(anchor="w")
        
        # Badge resep
        if obat["perlu_resep"]:
            badge = ctk.CTkLabel(content, text="⚠️ Perlu Resep", font=("Segoe UI", 9), text_color=ACCENT_RED, fg_color="#3a1a1a", corner_radius=4)
            badge.pack(anchor="w", pady=(5, 0), padx=2, ipadx=5, ipady=2)
        
        # Buttons
        btn_frame = ctk.CTkFrame(content, fg_color="transparent")
        btn_frame.pack(side="bottom", fill="x", pady=(10, 0))
        
        detail_btn = ctk.CTkButton(btn_frame, text="👁️", width=40, height=32, command=lambda: DetailObatPopup(self, obat))
        make_button_ghost(detail_btn)
        detail_btn.pack(side="left", padx=(0, 5))
        
        add_btn = ctk.CTkButton(btn_frame, text="➕ Keranjang", height=32, command=lambda: self.add_to_cart(obat))
        make_button_primary(add_btn)
        add_btn.pack(side="left", fill="x", expand=True)
        
        return card
    
    def add_to_cart(self, obat):
        self.shell.add_to_keranjang(obat, 1)
        # Show confirmation somehow

class DetailObatPopup(ctk.CTkToplevel):
    def __init__(self, parent, obat):
        super().__init__(parent)
        self.title("Detail Obat")
        self.geometry("500x600")
        self.configure(fg_color=BG_APP)
        self.resizable(False, False)
        self.grab_set()
        
        # Center
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 250
        y = (self.winfo_screenheight() // 2) - 300
        self.geometry(f"500x600+{x}+{y}")
        
        container = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_label = ctk.CTkLabel(container, text="💊 Detail Obat", font=("Segoe UI", 18, "bold"), text_color=ACCENT_TEAL)
        title_label.pack(pady=(20, 10))
        
        # Content
        scroll = ctk.CTkScrollableFrame(container, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        
        info = [
            ("Nama Obat", obat["nama"]),
            ("Kategori", obat["kategori"]),
            ("Harga", f"Rp {obat['harga']:,}"),
            ("Stok", f"{obat['stok']} {obat['satuan']}"),
            ("Produsen", obat["produsen"]),
            ("Kadaluarsa", obat["expired"]),
            ("Perlu Resep", "Ya" if obat["perlu_resep"] else "Tidak"),
            ("Deskripsi", obat["deskripsi"])
        ]
        
        for label, value in info:
            frame = ctk.CTkFrame(scroll, fg_color="#1e1e2e", corner_radius=RADIUS_SM)
            frame.pack(fill="x", pady=5)
            ctk.CTkLabel(frame, text=label, text_color=TEXT_SECONDARY, font=("Segoe UI", 11)).pack(anchor="w", padx=15, pady=(8, 2))
            ctk.CTkLabel(frame, text=str(value), text_color=TEXT_PRIMARY, font=("Segoe UI", 12, "bold"), wraplength=420, justify="left").pack(anchor="w", padx=15, pady=(2, 8))
        
        # Close button
        close_btn = ctk.CTkButton(container, text="Tutup", command=self.destroy, height=36)
        make_button_ghost(close_btn)
        close_btn.pack(pady=(5, 20))
