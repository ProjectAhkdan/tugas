import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.data_table import DataTable
from components.struk_popup import StrukPopup

class RiwayatView(ctk.CTkFrame):
    def __init__(self, parent, db, auth_manager):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.auth_manager = auth_manager
        
        # Table
        table_card = GlassCard(self, title="📜 Riwayat Transaksi Anda")
        table_card.pack(fill="both", expand=True)
        
        self.table = DataTable(table_card.inner,
            columns=["ID", "Tanggal", "Total", "Status", ""],
            col_widths=[100, 150, 120, 100, 100])
        self.table.pack(fill="both", expand=True)
        self.table.on_row_click(self.on_row_click)
        
        self.selected_transaksi = None
    
    def refresh(self):
        self.load_data()
    
    def load_data(self):
        user = self.auth_manager.get_current_user()
        pasien_id = user["id"]
        
        transaksi_list = self.db.get_transaksi_by_pasien(pasien_id)
        
        rows = []
        for trans in transaksi_list:
            rows.append([
                trans["id"],
                trans["tanggal"],
                f"Rp {trans['total']:,}",
                trans["status"],
                "👁️ Detail"
            ])
        
        self.table.load_data(rows)
    
    def on_row_click(self, row):
        trans_id = row[0]
        self.selected_transaksi = next((t for t in self.db.transaksi if t["id"] == trans_id), None)
        if self.selected_transaksi:
            StrukPopup(self, self.selected_transaksi)
