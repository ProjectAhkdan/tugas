import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.stat_card import StatCard
from components.data_table import DataTable
from components.bar_chart import BarChart
from datetime import datetime, timedelta

class LaporanView(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True)
        
        # Filter periode
        filter_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        filter_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(filter_frame, text="Periode:", text_color=TEXT_PRIMARY, font=("Segoe UI", 12)).pack(side="left", padx=(0, 10))
        
        periodes = ["Hari Ini", "Minggu Ini", "Bulan Ini"]
        self.periode_combo = ctk.CTkComboBox(filter_frame, values=periodes, width=150, height=36, fg_color="#1e1e2e", border_color=BORDER_GLASS, button_color=ACCENT_TEAL, command=lambda e: self.refresh())
        self.periode_combo.set("Bulan Ini")
        self.periode_combo.pack(side="left", padx=5)
        
        print_btn = ctk.CTkButton(filter_frame, text="🖨️ Cetak Laporan", height=36, command=self.print_laporan)
        make_button_ghost(print_btn)
        print_btn.pack(side="left", padx=20)
        
        # Stats
        stats_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        stats_frame.pack(fill="x", pady=(0, 20))
        stats_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        self.stat_pendapatan = StatCard(stats_frame, "Total Pendapatan", "Rp 0", ACCENT_TEAL, "💰")
        self.stat_pendapatan.grid(row=0, column=0, padx=5, sticky="ew")
        
        self.stat_transaksi = StatCard(stats_frame, "Jumlah Transaksi", "0", ACCENT_CYAN, "🛒")
        self.stat_transaksi.grid(row=0, column=1, padx=5, sticky="ew")
        
        self.stat_item_terjual = StatCard(stats_frame, "Item Terjual", "0", ACCENT_AMBER, "📦")
        self.stat_item_terjual.grid(row=0, column=2, padx=5, sticky="ew")
        
        # Chart
        chart_card = GlassCard(scroll, title="📊 Grafik Penjualan")
        chart_card.pack(fill="x", pady=(0, 20))
        
        self.chart = BarChart(chart_card.inner, height=250)
        self.chart.pack(fill="both", expand=True)
        
        # Tabs
        tab_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        tab_frame.pack(fill="x", pady=(0, 10))
        
        self.tab_buttons = {}
        tabs = [("Transaksi", "transaksi"), ("Stok Rendah", "stok"), ("Hampir Expired", "expired")]
        
        for text, tab_id in tabs:
            btn = ctk.CTkButton(tab_frame, text=text, height=36, command=lambda t=tab_id: self.switch_tab(t))
            make_button_ghost(btn)
            btn.pack(side="left", padx=5)
            self.tab_buttons[tab_id] = btn
        
        # Table
        table_card = GlassCard(scroll)
        table_card.pack(fill="both", expand=True)
        
        self.table = DataTable(table_card.inner,
            columns=["Col1", "Col2", "Col3", "Col4"],
            col_widths=[150, 150, 150, 150])
        self.table.pack(fill="both", expand=True)
        
        self.current_tab = "transaksi"
        self.refresh()
    
    def refresh(self):
        periode = self.periode_combo.get()
        periode_key = {"Hari Ini": "hari", "Minggu Ini": "minggu", "Bulan Ini": "bulan"}[periode]
        
        transaksi_list = self.db.get_all_transaksi(filter_periode=periode_key)
        
        # Stats
        total_pendapatan = sum(t["total"] for t in transaksi_list)
        total_transaksi = len(transaksi_list)
        total_item = sum(sum(item["qty"] for item in t["items"]) for t in transaksi_list)
        
        self.stat_pendapatan.update_value(f"Rp {total_pendapatan:,}")
        self.stat_transaksi.update_value(total_transaksi)
        self.stat_item_terjual.update_value(total_item)
        
        # Chart
        if periode_key == "bulan":
            days = 30
        elif periode_key == "minggu":
            days = 7
        else:
            days = 1
        
        data = []
        labels = []
        for i in range(min(days, 10) - 1, -1, -1):
            date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
            trans = [t for t in transaksi_list if t["tanggal"].startswith(date)]
            pendapatan = sum(t["total"] for t in trans)
            data.append(pendapatan / 1000)
            labels.append((datetime.now() - timedelta(days=i)).strftime("%d/%m"))
        
        self.chart.update_data(data, labels)
        
        # Load tab data
        self.switch_tab(self.current_tab)
    
    def switch_tab(self, tab_id):
        self.current_tab = tab_id
        
        for tid, btn in self.tab_buttons.items():
            if tid == tab_id:
                make_button_primary(btn)
            else:
                make_button_ghost(btn)
        
        if tab_id == "transaksi":
            self.load_transaksi_tab()
        elif tab_id == "stok":
            self.load_stok_tab()
        elif tab_id == "expired":
            self.load_expired_tab()
    
    def load_transaksi_tab(self):
        periode = self.periode_combo.get()
        periode_key = {"Hari Ini": "hari", "Minggu Ini": "minggu", "Bulan Ini": "bulan"}[periode]
        transaksi_list = self.db.get_all_transaksi(filter_periode=periode_key)
        
        self.table.columns = ["ID", "Pasien", "Tanggal", "Total"]
        self.table.col_widths = [100, 200, 150, 150]
        
        rows = []
        for t in transaksi_list:
            rows.append([t["id"], t["pasien_nama"], t["tanggal"], f"Rp {t['total']:,}"])
        self.table.load_data(rows)
    
    def load_stok_tab(self):
        low_stock = self.db.get_low_stock(10)
        
        self.table.columns = ["Nama Obat", "Kategori", "Stok", "Satuan"]
        self.table.col_widths = [250, 150, 100, 100]
        
        rows = []
        for obat in low_stock:
            rows.append([obat["nama"], obat["kategori"], obat["stok"], obat["satuan"]])
        self.table.load_data(rows)
    
    def load_expired_tab(self):
        near_exp = self.db.get_near_expired(30)
        
        self.table.columns = ["Nama Obat", "Kategori", "Stok", "Expired"]
        self.table.col_widths = [250, 150, 100, 100]
        
        rows = []
        for obat in near_exp:
            rows.append([obat["nama"], obat["kategori"], obat["stok"], obat["expired"]])
        self.table.load_data(rows)
    
    def print_laporan(self):
        PrintLaporanPopup(self, self.db)

class PrintLaporanPopup(ctk.CTkToplevel):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.title("Cetak Laporan")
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
        
        title_label = ctk.CTkLabel(container, text="📄 Laporan Penjualan", font=("Segoe UI", 18, "bold"), text_color=ACCENT_TEAL)
        title_label.pack(pady=(20, 10))
        
        # Content
        textbox = ctk.CTkTextbox(container, fg_color="#1e1e2e", text_color=TEXT_PRIMARY, font=("Consolas", 10))
        textbox.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Generate report
        report = "=" * 60 + "\n"
        report += "              PHARMACARE - LAPORAN PENJUALAN\n"
        report += "=" * 60 + "\n\n"
        report += f"Tanggal Cetak: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        report += f"Periode: Bulan Ini\n\n"
        
        transaksi_list = db.get_all_transaksi(filter_periode="bulan")
        total = sum(t["total"] for t in transaksi_list)
        
        report += f"Total Transaksi: {len(transaksi_list)}\n"
        report += f"Total Pendapatan: Rp {total:,}\n"
        report += "-" * 60 + "\n\n"
        
        report += "Daftar Transaksi:\n\n"
        for t in transaksi_list[:20]:
            report += f"{t['id']} | {t['tanggal']} | {t['pasien_nama'][:20].ljust(20)} | Rp {t['total']:>10,}\n"
        
        report += "\n" + "=" * 60 + "\n"
        
        textbox.insert("1.0", report)
        textbox.configure(state="disabled")
        
        # Close button
        close_btn = ctk.CTkButton(container, text="Tutup", command=self.destroy, height=36)
        make_button_ghost(close_btn)
        close_btn.pack(pady=(5, 20))
