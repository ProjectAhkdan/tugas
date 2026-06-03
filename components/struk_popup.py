import customtkinter as ctk
from config.theme import *

class StrukPopup(ctk.CTkToplevel):
    def __init__(self, parent, transaksi_data):
        super().__init__(parent)
        self.title("Struk Transaksi")
        self.geometry("450x600")
        self.configure(fg_color=BG_APP)
        self.resizable(False, False)
        self.grab_set()
        
        # Center
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 225
        y = (self.winfo_screenheight() // 2) - 300
        self.geometry(f"450x600+{x}+{y}")
        
        container = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_label = ctk.CTkLabel(container, text="STRUK PEMBAYARAN", font=("Segoe UI", 16, "bold"), text_color=ACCENT_TEAL)
        title_label.pack(pady=(20, 10))
        
        # Struk content
        struk_text = self._format_struk(transaksi_data)
        textbox = ctk.CTkTextbox(container, fg_color="#1e1e2e", text_color=TEXT_PRIMARY, font=("Consolas", 11), wrap="none")
        textbox.pack(fill="both", expand=True, padx=20, pady=10)
        textbox.insert("1.0", struk_text)
        textbox.configure(state="disabled")
        
        close_btn = ctk.CTkButton(container, text="Tutup", command=self.destroy, height=36)
        make_button_ghost(close_btn)
        close_btn.pack(pady=(5, 20))
    
    def _format_struk(self, data):
        struk = "="*40 + "\n"
        struk += "         PHARMACARE APOTEK\n"
        struk += "    Jl. Kesehatan Raya No. 123\n"
        struk += "         Tel: 021-1234567\n"
        struk += "="*40 + "\n\n"
        struk += f"No. Transaksi : {data['id']}\n"
        struk += f"Tanggal       : {data['tanggal']}\n"
        struk += f"Pasien        : {data['pasien_nama']}\n"
        struk += f"Kasir         : {data.get('kasir', 'Admin')}\n"
        struk += "-"*40 + "\n\n"
        
        for item in data['items']:
            nama = item['obat'][:25]
            qty = item['qty']
            harga = item['harga']
            subtotal = qty * harga
            struk += f"{nama}\n"
            struk += f"  {qty} x Rp {harga:,}".ljust(30) + f"Rp {subtotal:,}\n\n"
        
        struk += "-"*40 + "\n"
        struk += f"Subtotal".ljust(25) + f"Rp {data['subtotal']:,}\n"
        struk += f"Diskon".ljust(25) + f"Rp {data['diskon']:,}\n"
        struk += f"TOTAL".ljust(25) + f"Rp {data['total']:,}\n"
        struk += f"Bayar".ljust(25) + f"Rp {data['bayar']:,}\n"
        struk += f"Kembalian".ljust(25) + f"Rp {data['kembalian']:,}\n"
        struk += "="*40 + "\n"
        struk += "    Terima kasih atas kunjungan Anda\n"
        struk += "      Semoga lekas sembuh!\n"
        struk += "="*40 + "\n"
        
        return struk
