import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.data_table import DataTable

class KeranjangView(ctk.CTkFrame):
    def __init__(self, parent, db, shell):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.shell = shell
        
        # Main container
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True)
        container.grid_columnconfigure(0, weight=3)
        container.grid_columnconfigure(1, weight=1)
        container.grid_rowconfigure(0, weight=1)
        
        # Left - Cart items
        left_card = GlassCard(container, title="🛒 Item Keranjang")
        left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        self.cart_table = DataTable(left_card.inner,
            columns=["Nama", "Harga", "Qty", "Subtotal", ""],
            col_widths=[200, 100, 80, 100, 80])
        self.cart_table.pack(fill="both", expand=True)
        
        # Right - Summary
        right_card = GlassCard(container, title="📋 Ringkasan")
        right_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        
        summary_frame = ctk.CTkFrame(right_card.inner, fg_color="#1e1e2e", corner_radius=RADIUS_MD)
        summary_frame.pack(fill="x", pady=10)
        
        self.subtotal_label = ctk.CTkLabel(summary_frame, text="Subtotal: Rp 0", font=("Segoe UI", 12), text_color=TEXT_PRIMARY)
        self.subtotal_label.pack(anchor="w", padx=15, pady=8)
        
        self.total_label = ctk.CTkLabel(summary_frame, text="TOTAL: Rp 0", font=("Segoe UI", 18, "bold"), text_color=ACCENT_TEAL)
        self.total_label.pack(anchor="w", padx=15, pady=8)
        
        # Buttons
        btn_frame = ctk.CTkFrame(right_card.inner, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(20, 10))
        
        clear_btn = ctk.CTkButton(btn_frame, text="🗑️ Kosongkan", height=40, command=self.clear_cart)
        make_button_danger(clear_btn)
        clear_btn.pack(fill="x", pady=5)
        
        order_btn = ctk.CTkButton(btn_frame, text="✅ Buat Pesanan", height=40, command=self.create_order)
        make_button_primary(order_btn)
        order_btn.pack(fill="x", pady=5)
        
        self.msg_label = ctk.CTkLabel(right_card.inner, text="", text_color=ACCENT_TEAL, font=("Segoe UI", 10), wraplength=200)
        self.msg_label.pack(pady=10)
    
    def refresh(self):
        self.load_cart()
    
    def load_cart(self):
        rows = []
        for item in self.shell.keranjang:
            obat = item["obat"]
            qty = item["qty"]
            subtotal = qty * obat["harga"]
            rows.append([obat["nama"][:25], f"Rp {obat['harga']:,}", str(qty), f"Rp {subtotal:,}", "❌"])
        
        self.cart_table.load_data(rows)
        self.update_summary()
    
    def update_summary(self):
        subtotal = sum(item["qty"] * item["obat"]["harga"] for item in self.shell.keranjang)
        self.subtotal_label.configure(text=f"Subtotal: Rp {subtotal:,}")
        self.total_label.configure(text=f"TOTAL: Rp {subtotal:,}")
    
    def clear_cart(self):
        self.shell.keranjang = []
        self.load_cart()
        self.msg_label.configure(text="Keranjang dikosongkan")
    
    def create_order(self):
        if not self.shell.keranjang:
            self.msg_label.configure(text="Keranjang kosong!", text_color=ACCENT_RED)
            return
        
        # Simulate order
        import random
        order_id = f"ORD{random.randint(1000, 9999)}"
        
        # Show confirmation
        KonfirmasiPesananPopup(self, order_id, self.shell.keranjang, self.on_order_confirmed)
    
    def on_order_confirmed(self):
        self.shell.keranjang = []
        self.load_cart()
        self.msg_label.configure(text="✅ Pesanan berhasil!", text_color=ACCENT_TEAL)

class KonfirmasiPesananPopup(ctk.CTkToplevel):
    def __init__(self, parent, order_id, items, on_confirm):
        super().__init__(parent)
        self.title("Konfirmasi Pesanan")
        self.geometry("450x500")
        self.configure(fg_color=BG_APP)
        self.resizable(False, False)
        self.grab_set()
        
        # Center
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 225
        y = (self.winfo_screenheight() // 2) - 250
        self.geometry(f"450x500+{x}+{y}")
        
        container = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_label = ctk.CTkLabel(container, text="✅ Konfirmasi Pesanan", font=("Segoe UI", 18, "bold"), text_color=ACCENT_TEAL)
        title_label.pack(pady=(20, 10))
        
        # Order ID
        ctk.CTkLabel(container, text=f"Nomor Pesanan: {order_id}", font=("Segoe UI", 14, "bold"), text_color=TEXT_PRIMARY).pack(pady=10)
        
        # Items
        scroll = ctk.CTkScrollableFrame(container, fg_color="transparent", height=250)
        scroll.pack(fill="x", padx=20, pady=10)
        
        total = 0
        for item in items:
            obat = item["obat"]
            qty = item["qty"]
            subtotal = qty * obat["harga"]
            total += subtotal
            
            item_frame = ctk.CTkFrame(scroll, fg_color="#1e1e2e", corner_radius=RADIUS_SM)
            item_frame.pack(fill="x", pady=3)
            
            ctk.CTkLabel(item_frame, text=obat["nama"], text_color=TEXT_PRIMARY, font=("Segoe UI", 11)).pack(anchor="w", padx=15, pady=(8, 2))
            ctk.CTkLabel(item_frame, text=f"{qty} x Rp {obat['harga']:,} = Rp {subtotal:,}", text_color=TEXT_SECONDARY, font=("Segoe UI", 10)).pack(anchor="w", padx=15, pady=(2, 8))
        
        # Total
        total_label = ctk.CTkLabel(container, text=f"TOTAL: Rp {total:,}", font=("Segoe UI", 16, "bold"), text_color=ACCENT_TEAL)
        total_label.pack(pady=15)
        
        # Info
        info_label = ctk.CTkLabel(container, text="Pesanan akan diproses setelah konfirmasi.\nSilakan datang ke apotek untuk pembayaran.", font=("Segoe UI", 10), text_color=TEXT_MUTED, justify="center")
        info_label.pack(pady=5)
        
        # Buttons
        btn_frame = ctk.CTkFrame(container, fg_color="transparent")
        btn_frame.pack(pady=(10, 20))
        
        confirm_btn = ctk.CTkButton(btn_frame, text="Konfirmasi", width=120, height=36, command=lambda: [on_confirm(), self.destroy()])
        make_button_primary(confirm_btn)
        confirm_btn.pack(side="left", padx=5)
        
        cancel_btn = ctk.CTkButton(btn_frame, text="Batal", width=120, height=36, command=self.destroy)
        make_button_ghost(cancel_btn)
        cancel_btn.pack(side="left", padx=5)
