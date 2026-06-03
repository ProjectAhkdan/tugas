import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.data_table import DataTable
from components.struk_popup import StrukPopup
from datetime import datetime

class TransaksiView(ctk.CTkFrame):
    def __init__(self, parent, db, auth_manager):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.auth_manager = auth_manager
        self.keranjang = []
        
        # Main container
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True)
        container.grid_columnconfigure(0, weight=3)
        container.grid_columnconfigure(1, weight=2)
        container.grid_rowconfigure(0, weight=1)
        
        # Left panel - Obat list
        left_card = GlassCard(container, title="🔍 Pilih Obat")
        left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        search_frame = ctk.CTkFrame(left_card.inner, fg_color="transparent")
        search_frame.pack(fill="x", pady=(0, 10))
        
        self.search_entry = ctk.CTkEntry(search_frame, placeholder_text="Cari obat...", height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
        self.search_entry.pack(fill="x")
        self.search_entry.bind("<KeyRelease>", lambda e: self.load_obat())
        
        self.obat_table = DataTable(left_card.inner,
            columns=["Nama", "Harga", "Stok"],
            col_widths=[250, 100, 80])
        self.obat_table.pack(fill="both", expand=True)
        self.obat_table.on_row_click(self.add_to_cart)
        
        # Right panel - Keranjang
        right_card = GlassCard(container, title="🛒 Keranjang")
        right_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        
        # Pasien selection
        pasien_frame = ctk.CTkFrame(right_card.inner, fg_color="transparent")
        pasien_frame.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(pasien_frame, text="Pasien:", text_color=TEXT_PRIMARY).pack(anchor="w")
        pasien_names = ["Umum"] + [p["nama"] for p in self.db.pasien]
        self.pasien_combo = ctk.CTkComboBox(pasien_frame, values=pasien_names, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS, button_color=ACCENT_TEAL)
        self.pasien_combo.set("Umum")
        self.pasien_combo.pack(fill="x", pady=(5, 0))
        
        # Cart table
        self.cart_table = DataTable(right_card.inner,
            columns=["Obat", "Qty", "Harga", "Subtotal"],
            col_widths=[150, 50, 80, 100])
        self.cart_table.pack(fill="both", expand=True, pady=(10, 10))
        
        # Calculation
        calc_frame = ctk.CTkFrame(right_card.inner, fg_color="#1e1e2e", corner_radius=RADIUS_MD)
        calc_frame.pack(fill="x", pady=(10, 10), padx=5)
        
        self.subtotal_label = ctk.CTkLabel(calc_frame, text="Subtotal: Rp 0", font=("Segoe UI", 12), text_color=TEXT_PRIMARY)
        self.subtotal_label.pack(anchor="w", padx=15, pady=5)
        
        diskon_frame = ctk.CTkFrame(calc_frame, fg_color="transparent")
        diskon_frame.pack(fill="x", padx=15, pady=5)
        ctk.CTkLabel(diskon_frame, text="Diskon (%):", text_color=TEXT_SECONDARY, width=100).pack(side="left")
        self.diskon_entry = ctk.CTkEntry(diskon_frame, width=80, height=30, fg_color="#0f0f18", border_color=BORDER_GLASS)
        self.diskon_entry.insert(0, "0")
        self.diskon_entry.pack(side="left", padx=5)
        self.diskon_entry.bind("<KeyRelease>", lambda e: self.update_calculation())
        
        self.total_label = ctk.CTkLabel(calc_frame, text="TOTAL: Rp 0", font=("Segoe UI", 16, "bold"), text_color=ACCENT_TEAL)
        self.total_label.pack(anchor="w", padx=15, pady=5)
        
        bayar_frame = ctk.CTkFrame(calc_frame, fg_color="transparent")
        bayar_frame.pack(fill="x", padx=15, pady=5)
        ctk.CTkLabel(bayar_frame, text="Bayar:", text_color=TEXT_SECONDARY, width=100).pack(side="left")
        self.bayar_entry = ctk.CTkEntry(bayar_frame, width=150, height=30, fg_color="#0f0f18", border_color=BORDER_GLASS)
        self.bayar_entry.insert(0, "0")
        self.bayar_entry.pack(side="left", padx=5)
        self.bayar_entry.bind("<KeyRelease>", lambda e: self.update_calculation())
        
        self.kembalian_label = ctk.CTkLabel(calc_frame, text="Kembalian: Rp 0", font=("Segoe UI", 12), text_color=TEXT_SECONDARY)
        self.kembalian_label.pack(anchor="w", padx=15, pady=5)
        
        # Buttons
        btn_frame = ctk.CTkFrame(right_card.inner, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(10, 0))
        
        clear_btn = ctk.CTkButton(btn_frame, text="🗑️ Kosongkan", height=36, command=self.clear_cart)
        make_button_danger(clear_btn)
        clear_btn.pack(side="left", padx=5, fill="x", expand=True)
        
        process_btn = ctk.CTkButton(btn_frame, text="💳 Proses", height=36, command=self.process_transaction)
        make_button_primary(process_btn)
        process_btn.pack(side="left", padx=5, fill="x", expand=True)
        
        self.load_obat()
    
    def load_obat(self):
        search = self.search_entry.get().strip()
        obat_list = self.db.get_all_obat(search=search)
        obat_list = [o for o in obat_list if o["stok"] > 0]
        
        rows = []
        for obat in obat_list:
            rows.append([obat["nama"], f"Rp {obat['harga']:,}", obat["stok"]])
        self.obat_table.load_data(rows)
    
    def add_to_cart(self, row):
        obat_nama = row[0]
        obat = next((o for o in self.db.obat if o["nama"] == obat_nama), None)
        if not obat:
            return
        
        # Check if already in cart
        for item in self.keranjang:
            if item["obat"]["id"] == obat["id"]:
                if item["qty"] < obat["stok"]:
                    item["qty"] += 1
                break
        else:
            self.keranjang.append({"obat": obat, "qty": 1})
        
        self.update_cart_display()
    
    def update_cart_display(self):
        rows = []
        for item in self.keranjang:
            obat = item["obat"]
            qty = item["qty"]
            subtotal = qty * obat["harga"]
            rows.append([obat["nama"][:20], str(qty), f"Rp {obat['harga']:,}", f"Rp {subtotal:,}"])
        self.cart_table.load_data(rows)
        self.update_calculation()
    
    def update_calculation(self):
        subtotal = sum(item["qty"] * item["obat"]["harga"] for item in self.keranjang)
        
        try:
            diskon_persen = float(self.diskon_entry.get() or 0)
        except:
            diskon_persen = 0
        
        diskon = int(subtotal * diskon_persen / 100)
        total = subtotal - diskon
        
        try:
            bayar = int(self.bayar_entry.get() or 0)
        except:
            bayar = 0
        
        kembalian = bayar - total
        
        self.subtotal_label.configure(text=f"Subtotal: Rp {subtotal:,}")
        self.total_label.configure(text=f"TOTAL: Rp {total:,}")
        self.kembalian_label.configure(text=f"Kembalian: Rp {kembalian:,}")
    
    def clear_cart(self):
        self.keranjang = []
        self.update_cart_display()
    
    def process_transaction(self):
        if not self.keranjang:
            return
        
        subtotal = sum(item["qty"] * item["obat"]["harga"] for item in self.keranjang)
        
        try:
            diskon_persen = float(self.diskon_entry.get() or 0)
            bayar = int(self.bayar_entry.get() or 0)
        except:
            return
        
        diskon = int(subtotal * diskon_persen / 100)
        total = subtotal - diskon
        kembalian = bayar - total
        
        if bayar < total:
            return
        
        # Check stock
        for item in self.keranjang:
            if not self.db.kurangi_stok(item["obat"]["id"], item["qty"]):
                return
        
        # Get pasien
        pasien_nama = self.pasien_combo.get()
        if pasien_nama == "Umum":
            pasien_id = "UMUM"
        else:
            pasien = next((p for p in self.db.pasien if p["nama"] == pasien_nama), None)
            pasien_id = pasien["id"] if pasien else "UMUM"
        
        # Create transaction
        transaksi_data = {
            "pasien_id": pasien_id,
            "pasien_nama": pasien_nama,
            "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "items": [{"obat": item["obat"]["nama"], "qty": item["qty"], "harga": item["obat"]["harga"]} for item in self.keranjang],
            "subtotal": subtotal,
            "diskon": diskon,
            "total": total,
            "bayar": bayar,
            "kembalian": kembalian,
            "kasir": self.auth_manager.get_current_user()["username"]
        }
        
        transaksi = self.db.add_transaksi(transaksi_data)
        
        # Show struk
        StrukPopup(self, transaksi)
        
        # Reset
        self.keranjang = []
        self.bayar_entry.delete(0, "end")
        self.bayar_entry.insert(0, "0")
        self.diskon_entry.delete(0, "end")
        self.diskon_entry.insert(0, "0")
        self.update_cart_display()
        self.load_obat()
