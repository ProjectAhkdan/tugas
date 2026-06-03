import customtkinter as ctk
from config.theme import *
from components.glass_card import GlassCard
from components.stat_card import StatCard
from components.data_table import DataTable
from components.bar_chart import BarChart
from datetime import datetime, timedelta

class DashboardView(ctk.CTkFrame):
    def __init__(self, parent, db, admin_shell):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.admin_shell = admin_shell
        
        # Scrollable container
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True)
        
        # Row 1: Stats
        stats_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        stats_frame.pack(fill="x", pady=(0, 20))
        stats_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        self.stat_obat = StatCard(stats_frame, "Total Obat", 0, ACCENT_TEAL, "💊")
        self.stat_obat.grid(row=0, column=0, padx=5, sticky="ew")
        
        self.stat_transaksi = StatCard(stats_frame, "Transaksi Hari Ini", 0, ACCENT_CYAN, "🛒")
        self.stat_transaksi.grid(row=0, column=1, padx=5, sticky="ew")
        
        self.stat_pasien = StatCard(stats_frame, "Total Pasien", 0, ACCENT_AMBER, "👥")
        self.stat_pasien.grid(row=0, column=2, padx=5, sticky="ew")
        
        self.stat_pendapatan = StatCard(stats_frame, "Pendapatan Bulan Ini", "Rp 0", ACCENT_TEAL, "💰")
        self.stat_pendapatan.grid(row=0, column=3, padx=5, sticky="ew")
        
        # Row 2: Chart & Alerts
        row2 = ctk.CTkFrame(scroll, fg_color="transparent")
        row2.pack(fill="x", pady=(0, 20))
        row2.grid_columnconfigure((0, 1), weight=1)
        
        chart_card = GlassCard(row2)
        chart_card.grid(row=0, column=0, padx=(0, 10), sticky="nsew")
        self.chart = BarChart(chart_card.inner, title="Transaksi 7 Hari Terakhir", height=250)
        self.chart.pack(fill="both", expand=True)
        
        alert_card = GlassCard(row2, title="⚠️ Peringatan")
        alert_card.grid(row=0, column=1, padx=(10, 0), sticky="nsew")
        self.alert_text = ctk.CTkTextbox(alert_card.inner, fg_color="#1e1e2e", text_color=TEXT_PRIMARY, height=250, wrap="word")
        self.alert_text.pack(fill="both", expand=True)
        
        # Row 3: Recent transactions
        recent_card = GlassCard(scroll, title="📋 Transaksi Terbaru")
        recent_card.pack(fill="x", pady=(0, 20))
        
        self.recent_table = DataTable(recent_card.inner, 
            columns=["ID", "Pasien", "Total", "Tanggal", "Kasir"],
            col_widths=[80, 180, 120, 150, 100])
        self.recent_table.pack(fill="both", expand=True)
        
        # Shortcuts
        shortcut_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        shortcut_frame.pack(fill="x")
        
        btn1 = ctk.CTkButton(shortcut_frame, text="➕ Tambah Obat", height=36, command=lambda: admin_shell.navigate("obat"))
        make_button_primary(btn1)
        btn1.pack(side="left", padx=5)
        
        btn2 = ctk.CTkButton(shortcut_frame, text="🛒 Buat Transaksi", height=36, command=lambda: admin_shell.navigate("transaksi"))
        make_button_primary(btn2)
        btn2.pack(side="left", padx=5)
        
        btn3 = ctk.CTkButton(shortcut_frame, text="📋 Lihat Resep", height=36, command=lambda: admin_shell.navigate("resep"))
        make_button_ghost(btn3)
        btn3.pack(side="left", padx=5)
        
        self.refresh()
    
    def refresh(self):
        # Stats
        self.stat_obat.update_value(len(self.db.obat))
        transaksi_hari = self.db.get_all_transaksi(filter_periode="hari")
        self.stat_transaksi.update_value(len(transaksi_hari))
        self.stat_pasien.update_value(len(self.db.pasien))
        pendapatan = self.db.hitung_pendapatan("bulan")
        self.stat_pendapatan.update_value(f"Rp {pendapatan:,}")
        
        # Chart - 7 days
        data = []
        labels = []
        for i in range(6, -1, -1):
            date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
            trans = [t for t in self.db.transaksi if t["tanggal"].startswith(date)]
            data.append(len(trans))
            labels.append((datetime.now() - timedelta(days=i)).strftime("%d/%m"))
        self.chart.update_data(data, labels)
        
        # Alerts
        self.alert_text.delete("1.0", "end")
        low_stock = self.db.get_low_stock(10)
        near_exp = self.db.get_near_expired(30)
        
        if low_stock:
            self.alert_text.insert("end", "🔴 Stok Menipis:\n", "header")
            for obat in low_stock[:5]:
                self.alert_text.insert("end", f"  • {obat['nama']} (Stok: {obat['stok']})\n")
            self.alert_text.insert("end", "\n")
        
        if near_exp:
            self.alert_text.insert("end", "⚠️ Hampir Kadaluarsa:\n", "header")
            for obat in near_exp[:5]:
                self.alert_text.insert("end", f"  • {obat['nama']} (Exp: {obat['expired']})\n")
        
        if not low_stock and not near_exp:
            self.alert_text.insert("end", "✅ Tidak ada peringatan\n")
        
        # Recent transactions
        recent = self.db.get_all_transaksi()[:5]
        rows = []
        for t in recent:
            rows.append([t["id"], t["pasien_nama"], f"Rp {t['total']:,}", t["tanggal"], t.get("kasir", "-")])
        self.recent_table.load_data(rows)
