import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.data_table import DataTable
from components.form_popup import FormPopup
from datetime import datetime

class ResepPasienView(ctk.CTkFrame):
    def __init__(self, parent, db, auth_manager):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.auth_manager = auth_manager
        
        # Toolbar
        toolbar = ctk.CTkFrame(self, fg_color="transparent", height=60)
        toolbar.pack(fill="x", pady=(0, 20))
        
        upload_btn = ctk.CTkButton(toolbar, text="📤 Unggah Resep", height=36, command=self.show_upload_popup)
        make_button_primary(upload_btn)
        upload_btn.pack(side="left", padx=5)
        
        # Table
        table_card = GlassCard(self, title="📋 Resep Digital Anda")
        table_card.pack(fill="both", expand=True)
        
        self.table = DataTable(table_card.inner,
            columns=["ID", "Dokter", "Tanggal", "Status", ""],
            col_widths=[100, 200, 120, 100, 100])
        self.table.pack(fill="both", expand=True)
        self.table.on_row_click(self.on_row_click)
        
        self.selected_resep = None
    
    def refresh(self):
        self.load_data()
    
    def load_data(self):
        user = self.auth_manager.get_current_user()
        pasien_id = user["id"]
        
        resep_list = self.db.get_resep_by_pasien(pasien_id)
        
        rows = []
        for resep in resep_list:
            rows.append([
                resep["id"],
                resep["dokter"],
                resep["tanggal"],
                resep["status"],
                "👁️ Detail"
            ])
        
        self.table.load_data(rows)
    
    def on_row_click(self, row):
        resep_id = row[0]
        self.selected_resep = next((r for r in self.db.resep if r["id"] == resep_id), None)
        if self.selected_resep:
            DetailResepPopup(self, self.selected_resep)
    
    def show_upload_popup(self):
        UnggahResepPopup(self, self.db, self.auth_manager, self.load_data)

class UnggahResepPopup(FormPopup):
    def __init__(self, parent, db, auth_manager, callback):
        super().__init__(parent, "Unggah Resep Baru", 500, 500)
        self.db = db
        self.auth_manager = auth_manager
        self.callback = callback
        
        self.add_field("Nama Dokter", "entry")
        self.add_field("Nama Obat", "entry")
        self.add_field("Jumlah", "entry")
        self.add_field("Aturan Pakai", "entry")
        self.add_field("Catatan Tambahan", "textbox")
    
    def on_submit(self):
        values = self.get_values()
        
        if not values["Nama Dokter"] or not values["Nama Obat"]:
            self.show_error("Dokter dan nama obat harus diisi")
            return
        
        try:
            qty = int(values["Jumlah"])
        except:
            self.show_error("Jumlah harus angka")
            return
        
        user = self.auth_manager.get_current_user()
        
        data = {
            "pasien_id": user["id"],
            "pasien_nama": user["nama"],
            "dokter": values["Nama Dokter"],
            "tanggal": datetime.now().strftime("%Y-%m-%d"),
            "items": [{"obat": values["Nama Obat"], "qty": qty, "aturan": values["Aturan Pakai"]}],
            "catatan": values["Catatan Tambahan"]
        }
        
        self.db.add_resep(data)
        self.callback()
        self.destroy()

class DetailResepPopup(ctk.CTkToplevel):
    def __init__(self, parent, resep):
        super().__init__(parent)
        self.title("Detail Resep")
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
        
        title_label = ctk.CTkLabel(container, text="📋 Detail Resep", font=("Segoe UI", 18, "bold"), text_color=ACCENT_TEAL)
        title_label.pack(pady=(20, 10))
        
        # Content
        scroll = ctk.CTkScrollableFrame(container, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        
        info = [
            ("ID Resep", resep["id"]),
            ("Dokter", resep["dokter"]),
            ("Tanggal", resep["tanggal"]),
            ("Status", resep["status"]),
            ("Catatan", resep.get("catatan", "-"))
        ]
        
        for label, value in info:
            frame = ctk.CTkFrame(scroll, fg_color="#1e1e2e", corner_radius=RADIUS_SM)
            frame.pack(fill="x", pady=5)
            ctk.CTkLabel(frame, text=label, text_color=TEXT_SECONDARY, font=("Segoe UI", 11)).pack(anchor="w", padx=15, pady=(8, 2))
            ctk.CTkLabel(frame, text=str(value), text_color=TEXT_PRIMARY, font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=15, pady=(2, 8))
        
        # Items
        items_frame = ctk.CTkFrame(scroll, fg_color="#1e1e2e", corner_radius=RADIUS_SM)
        items_frame.pack(fill="x", pady=10)
        ctk.CTkLabel(items_frame, text="Item Obat:", text_color=TEXT_SECONDARY, font=("Segoe UI", 11)).pack(anchor="w", padx=15, pady=(8, 5))
        
        for item in resep["items"]:
            item_text = f"• {item['obat']} - {item['qty']} pcs\n  Aturan: {item['aturan']}"
            ctk.CTkLabel(items_frame, text=item_text, text_color=TEXT_PRIMARY, font=("Segoe UI", 11), anchor="w", justify="left").pack(anchor="w", padx=15, pady=5)
        
        # Close button
        close_btn = ctk.CTkButton(container, text="Tutup", command=self.destroy, height=36)
        make_button_ghost(close_btn)
        close_btn.pack(pady=(5, 20))
