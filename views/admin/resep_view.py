import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.data_table import DataTable
from components.form_popup import FormPopup

class ResepView(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        
        # Toolbar
        toolbar = ctk.CTkFrame(self, fg_color="transparent", height=60)
        toolbar.pack(fill="x", pady=(0, 20))
        
        statuses = ["Semua", "Menunggu", "Diproses", "Selesai"]
        self.filter_combo = ctk.CTkComboBox(toolbar, values=statuses, width=150, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS, button_color=ACCENT_TEAL, command=lambda e: self.load_data())
        self.filter_combo.set("Semua")
        self.filter_combo.pack(side="left", padx=(0, 20))
        
        add_btn = ctk.CTkButton(toolbar, text="➕ Tambah Resep", height=36, command=self.show_add_popup)
        make_button_primary(add_btn)
        add_btn.pack(side="left", padx=5)
        
        process_btn = ctk.CTkButton(toolbar, text="⏳ Proses", height=36, command=lambda: self.update_status("Diproses"))
        make_button_ghost(process_btn)
        process_btn.pack(side="left", padx=5)
        
        done_btn = ctk.CTkButton(toolbar, text="✅ Selesai", height=36, command=lambda: self.update_status("Selesai"))
        make_button_ghost(done_btn)
        done_btn.pack(side="left", padx=5)
        
        # Table
        table_card = GlassCard(self)
        table_card.pack(fill="both", expand=True)
        
        self.table = DataTable(table_card.inner,
            columns=["ID", "Pasien", "Dokter", "Tanggal", "Status", "Items"],
            col_widths=[80, 150, 150, 100, 100, 200])
        self.table.pack(fill="both", expand=True)
        self.table.on_row_click(self.on_row_click)
        
        self.selected_resep = None
        self.load_data()
    
    def load_data(self):
        status = self.filter_combo.get()
        resep_list = self.db.get_all_resep(status=status if status != "Semua" else None)
        
        rows = []
        for resep in resep_list:
            items_str = ", ".join([f"{item['obat']} ({item['qty']})" for item in resep["items"]])
            rows.append([
                resep["id"],
                resep["pasien_nama"],
                resep["dokter"],
                resep["tanggal"],
                resep["status"],
                items_str[:50]
            ])
        self.table.load_data(rows)
    
    def on_row_click(self, row):
        resep_id = row[0]
        self.selected_resep = next((r for r in self.db.resep if r["id"] == resep_id), None)
        if self.selected_resep:
            DetailResepPopup(self, self.selected_resep)
    
    def update_status(self, status):
        if not self.selected_resep:
            return
        
        self.db.update_status_resep(self.selected_resep["id"], status)
        
        if status == "Selesai":
            for item in self.selected_resep["items"]:
                obat = next((o for o in self.db.obat if o["nama"] == item["obat"]), None)
                if obat:
                    self.db.kurangi_stok(obat["id"], item["qty"])
        
        self.load_data()
    
    def show_add_popup(self):
        TambahResepPopup(self, self.db, self.load_data)

class TambahResepPopup(FormPopup):
    def __init__(self, parent, db, callback):
        super().__init__(parent, "Tambah Resep Baru", 500, 600)
        self.db = db
        self.callback = callback
        
        pasien_names = [p["nama"] for p in db.pasien]
        self.add_field("Pasien", "combobox", values=pasien_names)
        self.add_field("Nama Dokter", "entry")
        self.add_field("Tanggal (YYYY-MM-DD)", "entry").insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.add_field("Nama Obat", "entry")
        self.add_field("Jumlah", "entry")
        self.add_field("Aturan Pakai", "entry")
        self.add_field("Catatan", "textbox")
    
    def on_submit(self):
        values = self.get_values()
        
        if not values["Pasien"] or not values["Nama Dokter"]:
            self.show_error("Pasien dan dokter harus diisi")
            return
        
        pasien = next((p for p in self.db.pasien if p["nama"] == values["Pasien"]), None)
        if not pasien:
            return
        
        try:
            qty = int(values["Jumlah"])
        except:
            self.show_error("Jumlah harus angka")
            return
        
        data = {
            "pasien_id": pasien["id"],
            "pasien_nama": pasien["nama"],
            "dokter": values["Nama Dokter"],
            "tanggal": values["Tanggal (YYYY-MM-DD)"],
            "items": [{"obat": values["Nama Obat"], "qty": qty, "aturan": values["Aturan Pakai"]}],
            "catatan": values["Catatan"]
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
            ("Pasien", resep["pasien_nama"]),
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
