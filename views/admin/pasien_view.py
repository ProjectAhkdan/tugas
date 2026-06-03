import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.data_table import DataTable
from components.form_popup import FormPopup
from components.confirm_dialog import ConfirmDialog

class PasienView(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        
        # Toolbar
        toolbar = ctk.CTkFrame(self, fg_color="transparent", height=60)
        toolbar.pack(fill="x", pady=(0, 20))
        
        self.search_entry = ctk.CTkEntry(toolbar, placeholder_text="🔍 Cari pasien...", width=300, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS)
        self.search_entry.pack(side="left", padx=(0, 20))
        self.search_entry.bind("<KeyRelease>", lambda e: self.load_data())
        
        add_btn = ctk.CTkButton(toolbar, text="➕ Tambah Pasien", height=36, command=self.show_add_popup)
        make_button_primary(add_btn)
        add_btn.pack(side="left", padx=5)
        
        edit_btn = ctk.CTkButton(toolbar, text="✏️ Edit", height=36, command=self.show_edit_popup)
        make_button_ghost(edit_btn)
        edit_btn.pack(side="left", padx=5)
        
        detail_btn = ctk.CTkButton(toolbar, text="👁️ Detail", height=36, command=self.show_detail)
        make_button_ghost(detail_btn)
        detail_btn.pack(side="left", padx=5)
        
        delete_btn = ctk.CTkButton(toolbar, text="🗑️ Hapus", height=36, command=self.delete_pasien)
        make_button_danger(delete_btn)
        delete_btn.pack(side="left", padx=5)
        
        # Table
        table_card = GlassCard(self)
        table_card.pack(fill="both", expand=True)
        
        self.table = DataTable(table_card.inner,
            columns=["ID", "Nama", "Usia", "No HP", "Tgl Daftar", "Alergi"],
            col_widths=[70, 180, 70, 120, 100, 150])
        self.table.pack(fill="both", expand=True)
        self.table.on_row_click(self.on_row_click)
        
        self.selected_pasien = None
        self.load_data()
    
    def load_data(self):
        search = self.search_entry.get().strip()
        pasien_list = self.db.get_all_pasien(search=search)
        
        rows = []
        for pasien in pasien_list:
            rows.append([
                pasien["id"],
                pasien["nama"],
                pasien["usia"],
                pasien["telp"],
                pasien["tgl_daftar"],
                pasien.get("alergi", "-")
            ])
        self.table.load_data(rows)
    
    def on_row_click(self, row):
        pasien_id = row[0]
        self.selected_pasien = self.db.get_pasien_by_id(pasien_id)
    
    def show_add_popup(self):
        TambahPasienPopup(self, self.db, self.load_data)
    
    def show_edit_popup(self):
        if not self.selected_pasien:
            return
        EditPasienPopup(self, self.db, self.selected_pasien, self.load_data)
    
    def show_detail(self):
        if not self.selected_pasien:
            return
        DetailPasienPopup(self, self.db, self.selected_pasien)
    
    def delete_pasien(self):
        if not self.selected_pasien:
            return
        ConfirmDialog(self, f"Hapus pasien {self.selected_pasien['nama']}?", lambda: [self.db.delete_pasien(self.selected_pasien['id']), self.load_data()])

class TambahPasienPopup(FormPopup):
    def __init__(self, parent, db, callback):
        super().__init__(parent, "Tambah Pasien Baru", 500, 550)
        self.db = db
        self.callback = callback
        
        self.add_field("Nama Lengkap", "entry")
        self.add_field("Usia", "entry")
        self.add_field("No Telepon", "entry")
        self.add_field("Alamat", "textbox")
        self.add_field("Alergi", "entry")
    
    def on_submit(self):
        values = self.get_values()
        
        if not values["Nama Lengkap"]:
            self.show_error("Nama harus diisi")
            return
        
        try:
            usia = int(values["Usia"])
        except:
            self.show_error("Usia harus angka")
            return
        
        data = {
            "nama": values["Nama Lengkap"],
            "usia": usia,
            "telp": values["No Telepon"],
            "alamat": values["Alamat"],
            "alergi": values["Alergi"]
        }
        
        self.db.add_pasien(data)
        self.callback()
        self.destroy()

class EditPasienPopup(FormPopup):
    def __init__(self, parent, db, pasien, callback):
        super().__init__(parent, "Edit Pasien", 500, 550)
        self.db = db
        self.pasien = pasien
        self.callback = callback
        
        self.add_field("Nama Lengkap", "entry").insert(0, pasien["nama"])
        self.add_field("Usia", "entry").insert(0, str(pasien["usia"]))
        self.add_field("No Telepon", "entry").insert(0, pasien["telp"])
        self.add_field("Alamat", "textbox").insert("1.0", pasien["alamat"])
        self.add_field("Alergi", "entry").insert(0, pasien.get("alergi", ""))
    
    def on_submit(self):
        values = self.get_values()
        
        try:
            usia = int(values["Usia"])
        except:
            self.show_error("Usia harus angka")
            return
        
        data = {
            "nama": values["Nama Lengkap"],
            "usia": usia,
            "telp": values["No Telepon"],
            "alamat": values["Alamat"],
            "alergi": values["Alergi"]
        }
        
        self.db.update_pasien(self.pasien["id"], data)
        self.callback()
        self.destroy()

class DetailPasienPopup(ctk.CTkToplevel):
    def __init__(self, parent, db, pasien):
        super().__init__(parent)
        self.title("Detail Pasien")
        self.geometry("600x700")
        self.configure(fg_color=BG_APP)
        self.resizable(False, False)
        self.grab_set()
        
        # Center
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 300
        y = (self.winfo_screenheight() // 2) - 350
        self.geometry(f"600x700+{x}+{y}")
        
        container = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_label = ctk.CTkLabel(container, text="👤 Detail Pasien", font=("Segoe UI", 18, "bold"), text_color=ACCENT_TEAL)
        title_label.pack(pady=(20, 10))
        
        # Content
        scroll = ctk.CTkScrollableFrame(container, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        
        info = [
            ("ID Pasien", pasien["id"]),
            ("Nama", pasien["nama"]),
            ("Usia", f"{pasien['usia']} tahun"),
            ("No Telepon", pasien["telp"]),
            ("Alamat", pasien["alamat"]),
            ("Alergi", pasien.get("alergi", "-")),
            ("Tanggal Daftar", pasien["tgl_daftar"])
        ]
        
        for label, value in info:
            frame = ctk.CTkFrame(scroll, fg_color="#1e1e2e", corner_radius=RADIUS_SM)
            frame.pack(fill="x", pady=5)
            ctk.CTkLabel(frame, text=label, text_color=TEXT_SECONDARY, font=("Segoe UI", 11)).pack(anchor="w", padx=15, pady=(8, 2))
            ctk.CTkLabel(frame, text=str(value), text_color=TEXT_PRIMARY, font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=15, pady=(2, 8))
        
        # Riwayat transaksi
        ctk.CTkLabel(scroll, text="📋 Riwayat Transaksi", font=("Segoe UI", 14, "bold"), text_color=TEXT_PRIMARY).pack(anchor="w", pady=(15, 10))
        
        transaksi_list = db.get_transaksi_by_pasien(pasien["id"])
        
        if transaksi_list:
            for trans in transaksi_list[:5]:
                trans_frame = ctk.CTkFrame(scroll, fg_color="#1a1a2e", corner_radius=RADIUS_SM)
                trans_frame.pack(fill="x", pady=3)
                ctk.CTkLabel(trans_frame, text=f"{trans['id']} - {trans['tanggal']}", text_color=TEXT_SECONDARY, font=("Segoe UI", 10)).pack(anchor="w", padx=15, pady=(5, 2))
                ctk.CTkLabel(trans_frame, text=f"Total: Rp {trans['total']:,}", text_color=ACCENT_TEAL, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=15, pady=(2, 5))
        else:
            ctk.CTkLabel(scroll, text="Belum ada transaksi", text_color=TEXT_MUTED, font=("Segoe UI", 11)).pack(anchor="w", pady=5)
        
        # Close button
        close_btn = ctk.CTkButton(container, text="Tutup", command=self.destroy, height=36)
        make_button_ghost(close_btn)
        close_btn.pack(pady=(5, 20))
