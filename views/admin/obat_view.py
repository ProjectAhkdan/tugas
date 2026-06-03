import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.data_table import DataTable
from components.form_popup import FormPopup
from components.confirm_dialog import ConfirmDialog
from datetime import datetime

class ObatView(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        
        # Toolbar
        toolbar = ctk.CTkFrame(self, fg_color="transparent", height=60)
        toolbar.pack(fill="x", pady=(0, 20))
        
        self.search_entry = ctk.CTkEntry(toolbar, placeholder_text="🔍 Cari obat...", width=300, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
        self.search_entry.pack(side="left", padx=(0, 10))
        self.search_entry.bind("<KeyRelease>", lambda e: self.load_data())
        
        categories = ["Semua", "Analgesik", "Antibiotik", "Lambung", "Vitamin", "Antihistamin", "Diabetes", "Kardiovaskular", "Herbal", "Antiseptik", "P3K", "Pernapasan"]
        self.filter_combo = ctk.CTkComboBox(toolbar, values=categories, width=150, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS, button_color=ACCENT_TEAL, command=lambda e: self.load_data())
        self.filter_combo.set("Semua")
        self.filter_combo.pack(side="left", padx=(0, 20))
        
        add_btn = ctk.CTkButton(toolbar, text="➕ Tambah Obat", height=36, command=self.show_add_popup)
        make_button_primary(add_btn)
        add_btn.pack(side="left", padx=5)
        
        edit_btn = ctk.CTkButton(toolbar, text="✏️ Edit", height=36, command=self.show_edit_popup)
        make_button_ghost(edit_btn)
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = ctk.CTkButton(toolbar, text="🗑️ Hapus", height=36, command=self.delete_obat)
        make_button_danger(delete_btn)
        delete_btn.pack(side="left", padx=5)
        
        # Table
        table_card = GlassCard(self)
        table_card.pack(fill="both", expand=True)
        
        self.table = DataTable(table_card.inner,
            columns=["ID", "Nama", "Kategori", "Harga", "Stok", "Satuan", "Expired", "Status"],
            col_widths=[70, 180, 100, 100, 70, 70, 100, 100])
        self.table.pack(fill="both", expand=True)
        self.table.on_row_click(self.on_row_click)
        
        self.selected_obat = None
        self.load_data()
    
    def load_data(self):
        search = self.search_entry.get().strip()
        kategori = self.filter_combo.get()
        obat_list = self.db.get_all_obat(filter_kategori=kategori if kategori != "Semua" else None, search=search)
        
        rows = []
        for obat in obat_list:
            status = self.get_status(obat)
            rows.append([
                obat["id"],
                obat["nama"],
                obat["kategori"],
                f"Rp {obat['harga']:,}",
                obat["stok"],
                obat["satuan"],
                obat["expired"],
                status
            ])
        self.table.load_data(rows)
    
    def get_status(self, obat):
        if obat["stok"] == 0:
            return "❌ Habis"
        elif obat["stok"] <= 10:
            return "⚠️ Menipis"
        
        exp_date = datetime.strptime(obat["expired"], "%Y-%m-%d")
        if exp_date < datetime.now():
            return "🚫 Expired"
        elif (exp_date - datetime.now()).days <= 30:
            return "⏰ Hampir Exp"
        
        return "✅ Tersedia"
    
    def on_row_click(self, row):
        obat_id = row[0]
        self.selected_obat = self.db.get_obat_by_id(obat_id)
    
    def show_add_popup(self):
        TambahObatPopup(self, self.db, self.load_data)
    
    def show_edit_popup(self):
        if not self.selected_obat:
            return
        EditObatPopup(self, self.db, self.selected_obat, self.load_data)
    
    def delete_obat(self):
        if not self.selected_obat:
            return
        ConfirmDialog(self, f"Hapus obat {self.selected_obat['nama']}?", lambda: [self.db.delete_obat(self.selected_obat['id']), self.load_data()])

class TambahObatPopup(FormPopup):
    def __init__(self, parent, db, callback):
        super().__init__(parent, "Tambah Obat Baru", 500, 650)
        self.db = db
        self.callback = callback
        
        self.add_field("Nama Obat", "entry")
        self.add_field("Kategori", "combobox", values=["Analgesik", "Antibiotik", "Lambung", "Vitamin", "Antihistamin", "Diabetes", "Kardiovaskular", "Herbal", "Antiseptik", "P3K", "Pernapasan"])
        self.add_field("Harga", "entry")
        self.add_field("Stok", "entry")
        self.add_field("Satuan", "combobox", values=["Strip", "Box", "Botol", "Sachet", "Tube"])
        self.add_field("Produsen", "entry")
        self.add_field("Tanggal Kadaluarsa (YYYY-MM-DD)", "entry")
        self.add_field("Deskripsi", "textbox")
        self.add_field("Perlu Resep", "checkbox")
    
    def on_submit(self):
        values = self.get_values()
        
        if not values["Nama Obat"] or not values["Kategori"]:
            self.show_error("Nama dan kategori harus diisi")
            return
        
        try:
            harga = int(values["Harga"])
            stok = int(values["Stok"])
        except:
            self.show_error("Harga dan stok harus berupa angka")
            return
        
        data = {
            "nama": values["Nama Obat"],
            "kategori": values["Kategori"],
            "harga": harga,
            "stok": stok,
            "satuan": values["Satuan"],
            "produsen": values["Produsen"],
            "expired": values["Tanggal Kadaluarsa (YYYY-MM-DD)"],
            "deskripsi": values["Deskripsi"],
            "perlu_resep": values["Perlu Resep"]
        }
        
        self.db.add_obat(data)
        self.callback()
        self.destroy()

class EditObatPopup(FormPopup):
    def __init__(self, parent, db, obat, callback):
        super().__init__(parent, "Edit Obat", 500, 650)
        self.db = db
        self.obat = obat
        self.callback = callback
        
        self.add_field("Nama Obat", "entry").insert(0, obat["nama"])
        combo = self.add_field("Kategori", "combobox", values=["Analgesik", "Antibiotik", "Lambung", "Vitamin", "Antihistamin", "Diabetes", "Kardiovaskular", "Herbal", "Antiseptik", "P3K", "Pernapasan"])
        combo.set(obat["kategori"])
        self.add_field("Harga", "entry").insert(0, str(obat["harga"]))
        self.add_field("Stok", "entry").insert(0, str(obat["stok"]))
        combo2 = self.add_field("Satuan", "combobox", values=["Strip", "Box", "Botol", "Sachet", "Tube"])
        combo2.set(obat["satuan"])
        self.add_field("Produsen", "entry").insert(0, obat["produsen"])
        self.add_field("Tanggal Kadaluarsa (YYYY-MM-DD)", "entry").insert(0, obat["expired"])
        self.add_field("Deskripsi", "textbox").insert("1.0", obat["deskripsi"])
        checkbox = self.add_field("Perlu Resep", "checkbox")
        if obat["perlu_resep"]:
            checkbox.select()
    
    def on_submit(self):
        values = self.get_values()
        
        try:
            harga = int(values["Harga"])
            stok = int(values["Stok"])
        except:
            self.show_error("Harga dan stok harus berupa angka")
            return
        
        data = {
            "nama": values["Nama Obat"],
            "kategori": values["Kategori"],
            "harga": harga,
            "stok": stok,
            "satuan": values["Satuan"],
            "produsen": values["Produsen"],
            "expired": values["Tanggal Kadaluarsa (YYYY-MM-DD)"],
            "deskripsi": values["Deskripsi"],
            "perlu_resep": values["Perlu Resep"]
        }
        
        self.db.update_obat(self.obat["id"], data)
        self.callback()
        self.destroy()
