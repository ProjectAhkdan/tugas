# PharmaCare - Pharmacy Management System

Sistem Manajemen Apotek lengkap menggunakan Python & CustomTkinter dengan desain Liquid Glass UI.

## 📋 Fitur Utama

### 🔐 Autentikasi
- Login multi-role (Admin, Apoteker, Pasien)
- Session management
- Role-based access control

### 👨‍💼 Fitur Admin/Apoteker
- **Dashboard**: Statistik real-time, grafik penjualan, alert stok & expired
- **Manajemen Obat**: CRUD obat, filter kategori, search, status tracking
- **Transaksi/Kasir**: Point of Sale lengkap dengan keranjang, diskon, struk
- **Manajemen Resep**: Proses resep dokter, tracking status
- **Data Pasien**: CRUD pasien, riwayat transaksi, info alergi
- **Laporan**: Statistik penjualan, grafik, export laporan
- **Pengaturan**: Profil user, info apotek, ubah password

### 👤 Fitur Pasien
- **Beranda**: Welcome screen, statistik, info promo
- **Katalog Obat**: Browse obat, filter, search, detail produk
- **Keranjang**: Shopping cart, simulasi pemesanan
- **Riwayat**: Transaksi history, view struk
- **Resep Digital**: Upload resep, tracking status
- **Profil**: Info personal, statistik pembelian

## 🎨 Liquid Glass UI Design

- **Dark Mode** dengan frosted glass effect
- **Warna Aksen**: Teal/Cyan untuk primary, Amber/Red untuk alerts
- **Komponen Reusable**: GlassCard, StatCard, DataTable, BarChart
- **Responsif** dengan grid layout 3 kolom
- **Smooth transitions** dan hover effects

## 📦 Instalasi

```bash
# Install dependencies
pip install customtkinter

# Jalankan aplikasi
python main.py
```

## 🔑 Login Credentials

| Role      | Username  | Password   |
|-----------|-----------|------------|
| Admin     | admin     | admin123   |
| Apoteker  | apoteker  | apotek123  |
| Pasien 1  | budi      | budi123    |
| Pasien 2  | siti      | siti123    |

## 📁 Struktur Project

```
pharmacare/
├── main.py                    # Entry point
├── requirements.txt           # Dependencies
├── config/
│   └── theme.py              # Liquid Glass theme constants
├── database/
│   └── dummy_data.py         # In-memory database & dummy data
├── auth/
│   └── auth_manager.py       # Authentication logic
├── components/
│   ├── glass_card.py         # Reusable glass card widget
│   ├── stat_card.py          # Statistics card widget
│   ├── data_table.py         # Data table widget
│   ├── sidebar_button.py     # Sidebar navigation button
│   ├── form_popup.py         # Base form popup
│   ├── confirm_dialog.py     # Confirmation dialog
│   ├── struk_popup.py        # Receipt popup
│   └── bar_chart.py          # Bar chart widget
└── views/
    ├── login_view.py         # Login screen
    ├── admin/
    │   ├── admin_shell.py    # Admin layout shell
    │   ├── dashboard_view.py # Dashboard
    │   ├── obat_view.py      # Medicine management
    │   ├── transaksi_view.py # POS/Transaction
    │   ├── resep_view.py     # Prescription management
    │   ├── pasien_view.py    # Patient management
    │   ├── laporan_view.py   # Reports & statistics
    │   └── settings_view.py  # Settings
    └── pasien/
        ├── pasien_shell.py   # Patient layout shell
        ├── beranda_view.py   # Home
        ├── katalog_view.py   # Product catalog
        ├── keranjang_view.py # Shopping cart
        ├── riwayat_view.py   # Transaction history
        ├── resep_pasien_view.py # Digital prescriptions
        └── profil_view.py    # Profile
```

## 💾 Data Dummy

- **Users**: 4 akun (1 admin, 1 apoteker, 2 pasien)
- **Obat**: 15+ produk dengan berbagai kategori
- **Pasien**: 5 data pasien lengkap dengan alergi
- **Transaksi**: 8+ riwayat transaksi
- **Resep**: 5+ resep dengan status berbeda

## 🚀 Teknologi

- **Python 3.10+**
- **CustomTkinter 5.2+** - Modern UI framework
- **In-Memory Database** - Dict & List Python native
- **Tkinter Canvas** - Custom chart rendering

## 📝 Catatan

- Aplikasi menggunakan data dummy in-memory (tidak persisten)
- Password disimpan plain text (untuk demo saja)
- Fitur edit profil & ubah password bersifat simulasi
- Transaksi pasien adalah simulasi pemesanan

## 👨‍💻 Developer

Dibuat dengan ❤️ menggunakan Python & CustomTkinter
