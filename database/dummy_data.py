from datetime import datetime, timedelta

class DummyDatabase:
    def __init__(self):
        self.users = [
            {"id": "U001", "username": "admin", "password": "admin123", "role": "admin", "nama": "Administrator"},
            {"id": "U002", "username": "apoteker", "password": "apotek123", "role": "apoteker", "nama": "Apoteker Utama"},
            {"id": "P001", "username": "budi", "password": "budi123", "role": "pasien", "nama": "Budi Santoso", "usia": 35, "telp": "081234567890", "alamat": "Jl. Sudirman No. 123", "alergi": "Penisilin"},
            {"id": "P002", "username": "siti", "password": "siti123", "role": "pasien", "nama": "Siti Nurhaliza", "usia": 28, "telp": "081298765432", "alamat": "Jl. Thamrin No. 45", "alergi": "Tidak ada"}
        ]
        
        self.obat = [
            {"id": "OB001", "nama": "Paracetamol 500mg", "kategori": "Analgesik", "harga": 5000, "stok": 150, "satuan": "Strip", "produsen": "Kimia Farma", "expired": "2026-12-31", "deskripsi": "Obat pereda nyeri dan demam", "perlu_resep": False},
            {"id": "OB002", "nama": "Amoxicillin 500mg", "kategori": "Antibiotik", "harga": 15000, "stok": 8, "satuan": "Strip", "produsen": "Indofarma", "expired": "2026-08-15", "deskripsi": "Antibiotik untuk infeksi bakteri", "perlu_resep": True},
            {"id": "OB003", "nama": "Omeprazole 20mg", "kategori": "Lambung", "harga": 12000, "stok": 60, "satuan": "Strip", "produsen": "Dexa Medica", "expired": "2026-10-20", "deskripsi": "Obat maag dan GERD", "perlu_resep": True},
            {"id": "OB004", "nama": "Vitamin C 1000mg", "kategori": "Vitamin", "harga": 25000, "stok": 0, "satuan": "Box", "produsen": "Kalbe", "expired": "2027-03-15", "deskripsi": "Suplemen vitamin C", "perlu_resep": False},
            {"id": "OB005", "nama": "Ibuprofen 400mg", "kategori": "Analgesik", "harga": 8000, "stok": 90, "satuan": "Strip", "produsen": "Tempo Scan", "expired": "2026-11-30", "deskripsi": "Anti inflamasi dan pereda nyeri", "perlu_resep": False},
            {"id": "OB006", "nama": "Cetirizine 10mg", "kategori": "Antihistamin", "harga": 6000, "stok": 5, "satuan": "Strip", "produsen": "Sanbe", "expired": "2026-09-25", "deskripsi": "Obat alergi", "perlu_resep": False},
            {"id": "OB007", "nama": "Metformin 500mg", "kategori": "Diabetes", "harga": 18000, "stok": 45, "satuan": "Strip", "produsen": "Pharos", "expired": "2026-07-10", "deskripsi": "Obat diabetes tipe 2", "perlu_resep": True},
            {"id": "OB008", "nama": "Amlodipine 5mg", "kategori": "Kardiovaskular", "harga": 20000, "stok": 30, "satuan": "Strip", "produsen": "Novartis", "expired": "2026-12-01", "deskripsi": "Obat hipertensi", "perlu_resep": True},
            {"id": "OB009", "nama": "Antasida Doen", "kategori": "Lambung", "harga": 3000, "stok": 120, "satuan": "Sachet", "produsen": "Dankos", "expired": "2026-06-20", "deskripsi": "Obat maag tablet kunyah", "perlu_resep": False},
            {"id": "OB010", "nama": "Minyak Kayu Putih", "kategori": "Herbal", "harga": 15000, "stok": 75, "satuan": "Botol", "produsen": "Cap Lang", "expired": "2027-01-15", "deskripsi": "Minyak aromaterapi", "perlu_resep": False},
            {"id": "OB011", "nama": "Betadine 30ml", "kategori": "Antiseptik", "harga": 22000, "stok": 4, "satuan": "Botol", "produsen": "Mahakam Beta", "expired": "2026-05-30", "deskripsi": "Antiseptik luka", "perlu_resep": False},
            {"id": "OB012", "nama": "Hansaplast", "kategori": "P3K", "harga": 12000, "stok": 85, "satuan": "Box", "produsen": "Beiersdorf", "expired": "2028-01-01", "deskripsi": "Plester luka", "perlu_resep": False},
            {"id": "OB013", "nama": "Rivanol", "kategori": "Antiseptik", "harga": 8000, "stok": 55, "satuan": "Botol", "produsen": "Ikapharmindo", "expired": "2026-08-30", "deskripsi": "Cairan pembersih luka", "perlu_resep": False},
            {"id": "OB014", "nama": "Promag", "kategori": "Lambung", "harga": 4500, "stok": 110, "satuan": "Strip", "produsen": "Kalbe", "expired": "2026-11-15", "deskripsi": "Obat maag", "perlu_resep": False},
            {"id": "OB015", "nama": "OBH Combi Batuk", "kategori": "Pernapasan", "harga": 18000, "stok": 9, "satuan": "Botol", "produsen": "Combiphar", "expired": "2026-07-05", "deskripsi": "Obat batuk dan flu", "perlu_resep": False}
        ]
        
        self.pasien = [
            {"id": "P001", "nama": "Budi Santoso", "usia": 35, "telp": "081234567890", "alamat": "Jl. Sudirman No. 123", "alergi": "Penisilin", "tgl_daftar": "2025-01-15"},
            {"id": "P002", "nama": "Siti Nurhaliza", "usia": 28, "telp": "081298765432", "alamat": "Jl. Thamrin No. 45", "alergi": "Tidak ada", "tgl_daftar": "2025-02-10"},
            {"id": "P003", "nama": "Ahmad Yani", "usia": 42, "telp": "081377778888", "alamat": "Jl. Gatot Subroto No. 89", "alergi": "Sulfa", "tgl_daftar": "2024-11-20"},
            {"id": "P004", "nama": "Rina Wati", "usia": 31, "telp": "081455556666", "alamat": "Jl. Diponegoro No. 12", "alergi": "Tidak ada", "tgl_daftar": "2025-03-05"},
            {"id": "P005", "nama": "Joko Widodo", "usia": 50, "telp": "081599998888", "alamat": "Jl. Ahmad Yani No. 67", "alergi": "Aspirin", "tgl_daftar": "2024-12-01"}
        ]
        
        self.transaksi = [
            {"id": "TR001", "pasien_id": "P001", "pasien_nama": "Budi Santoso", "tanggal": "2026-06-01 10:30", "items": [{"obat": "Paracetamol 500mg", "qty": 2, "harga": 5000}], "subtotal": 10000, "diskon": 0, "total": 10000, "bayar": 20000, "kembalian": 10000, "status": "Selesai", "kasir": "admin"},
            {"id": "TR002", "pasien_id": "P002", "pasien_nama": "Siti Nurhaliza", "tanggal": "2026-06-01 14:15", "items": [{"obat": "Vitamin C 1000mg", "qty": 1, "harga": 25000}, {"obat": "Ibuprofen 400mg", "qty": 1, "harga": 8000}], "subtotal": 33000, "diskon": 3300, "total": 29700, "bayar": 30000, "kembalian": 300, "status": "Selesai", "kasir": "apoteker"},
            {"id": "TR003", "pasien_id": "P003", "pasien_nama": "Ahmad Yani", "tanggal": "2026-06-02 09:00", "items": [{"obat": "Metformin 500mg", "qty": 2, "harga": 18000}], "subtotal": 36000, "diskon": 0, "total": 36000, "bayar": 50000, "kembalian": 14000, "status": "Selesai", "kasir": "admin"},
            {"id": "TR004", "pasien_id": "P001", "pasien_nama": "Budi Santoso", "tanggal": "2026-06-02 11:45", "items": [{"obat": "Promag", "qty": 3, "harga": 4500}], "subtotal": 13500, "diskon": 0, "total": 13500, "bayar": 15000, "kembalian": 1500, "status": "Selesai", "kasir": "admin"},
            {"id": "TR005", "pasien_id": "P004", "pasien_nama": "Rina Wati", "tanggal": "2026-06-02 15:30", "items": [{"obat": "Cetirizine 10mg", "qty": 2, "harga": 6000}, {"obat": "Minyak Kayu Putih", "qty": 1, "harga": 15000}], "subtotal": 27000, "diskon": 2700, "total": 24300, "bayar": 25000, "kembalian": 700, "status": "Selesai", "kasir": "apoteker"},
            {"id": "TR006", "pasien_id": "P005", "pasien_nama": "Joko Widodo", "tanggal": "2026-06-03 08:20", "items": [{"obat": "Amlodipine 5mg", "qty": 1, "harga": 20000}], "subtotal": 20000, "diskon": 0, "total": 20000, "bayar": 20000, "kembalian": 0, "status": "Selesai", "kasir": "admin"},
            {"id": "TR007", "pasien_id": "P002", "pasien_nama": "Siti Nurhaliza", "tanggal": "2026-06-03 10:10", "items": [{"obat": "OBH Combi Batuk", "qty": 1, "harga": 18000}, {"obat": "Paracetamol 500mg", "qty": 1, "harga": 5000}], "subtotal": 23000, "diskon": 0, "total": 23000, "bayar": 25000, "kembalian": 2000, "status": "Selesai", "kasir": "admin"},
            {"id": "TR008", "pasien_id": "P003", "pasien_nama": "Ahmad Yani", "tanggal": "2026-06-03 13:00", "items": [{"obat": "Omeprazole 20mg", "qty": 1, "harga": 12000}, {"obat": "Antasida Doen", "qty": 5, "harga": 3000}], "subtotal": 27000, "diskon": 0, "total": 27000, "bayar": 30000, "kembalian": 3000, "status": "Selesai", "kasir": "apoteker"}
        ]
        
        self.resep = [
            {"id": "RS001", "pasien_id": "P001", "pasien_nama": "Budi Santoso", "dokter": "Dr. Susanto, Sp.PD", "tanggal": "2026-05-28", "items": [{"obat": "Omeprazole 20mg", "qty": 10, "aturan": "1x1 sebelum makan"}], "status": "Selesai", "catatan": "Pasien GERD"},
            {"id": "RS002", "pasien_id": "P003", "pasien_nama": "Ahmad Yani", "dokter": "Dr. Andi, Sp.JP", "tanggal": "2026-06-01", "items": [{"obat": "Amlodipine 5mg", "qty": 30, "aturan": "1x1 pagi"}], "status": "Diproses", "catatan": "Hipertensi stage 1"},
            {"id": "RS003", "pasien_id": "P005", "pasien_nama": "Joko Widodo", "dokter": "Dr. Budi, Sp.PD", "tanggal": "2026-06-02", "items": [{"obat": "Metformin 500mg", "qty": 60, "aturan": "2x1 setelah makan"}], "status": "Menunggu", "catatan": "Diabetes tipe 2 terkontrol"},
            {"id": "RS004", "pasien_id": "P002", "pasien_nama": "Siti Nurhaliza", "dokter": "Dr. Lina, Sp.THT", "tanggal": "2026-06-03", "items": [{"obat": "Amoxicillin 500mg", "qty": 10, "aturan": "3x1 sesudah makan"}], "status": "Menunggu", "catatan": "Infeksi telinga"},
            {"id": "RS005", "pasien_id": "P004", "pasien_nama": "Rina Wati", "dokter": "Dr. Maya, Sp.A", "tanggal": "2026-05-30", "items": [{"obat": "Cetirizine 10mg", "qty": 10, "aturan": "1x1 malam"}], "status": "Selesai", "catatan": "Rhinitis alergi"}
        ]
        
        self.settings = {
            "nama_apotek": "PharmaCare",
            "alamat": "Jl. Kesehatan Raya No. 123, Jakarta",
            "telp": "021-1234567",
            "jam_buka": "08:00 - 21:00",
            "email": "info@pharmacare.id"
        }
        
        self._next_obat_id = 16
        self._next_pasien_id = 6
        self._next_transaksi_id = 9
        self._next_resep_id = 6
    
    # OBAT CRUD
    def get_all_obat(self, filter_kategori=None, search=None):
        result = self.obat.copy()
        if filter_kategori and filter_kategori != "Semua":
            result = [o for o in result if o["kategori"] == filter_kategori]
        if search:
            result = [o for o in result if search.lower() in o["nama"].lower()]
        return result
    
    def get_obat_by_id(self, obat_id):
        return next((o for o in self.obat if o["id"] == obat_id), None)
    
    def add_obat(self, data):
        obat_id = f"OB{self._next_obat_id:03d}"
        self._next_obat_id += 1
        new_obat = {"id": obat_id, **data}
        self.obat.append(new_obat)
        return new_obat
    
    def update_obat(self, obat_id, data):
        obat = self.get_obat_by_id(obat_id)
        if obat:
            obat.update(data)
            return obat
        return None
    
    def delete_obat(self, obat_id):
        self.obat = [o for o in self.obat if o["id"] != obat_id]
        return True
    
    def kurangi_stok(self, obat_id, jumlah):
        obat = self.get_obat_by_id(obat_id)
        if obat and obat["stok"] >= jumlah:
            obat["stok"] -= jumlah
            return True
        return False
    
    # TRANSAKSI
    def get_all_transaksi(self, filter_periode=None):
        result = self.transaksi.copy()
        if filter_periode:
            today = datetime.now()
            if filter_periode == "hari":
                result = [t for t in result if t["tanggal"].startswith(today.strftime("%Y-%m-%d"))]
            elif filter_periode == "minggu":
                week_ago = today - timedelta(days=7)
                result = [t for t in result if datetime.strptime(t["tanggal"], "%Y-%m-%d %H:%M") >= week_ago]
            elif filter_periode == "bulan":
                result = [t for t in result if t["tanggal"].startswith(today.strftime("%Y-%m"))]
        return sorted(result, key=lambda x: x["tanggal"], reverse=True)
    
    def get_transaksi_by_pasien(self, pasien_id):
        return [t for t in self.transaksi if t["pasien_id"] == pasien_id]
    
    def add_transaksi(self, data):
        trans_id = f"TR{self._next_transaksi_id:03d}"
        self._next_transaksi_id += 1
        new_trans = {"id": trans_id, "status": "Selesai", **data}
        self.transaksi.append(new_trans)
        return new_trans
    
    def hitung_pendapatan(self, periode="bulan"):
        transaksi = self.get_all_transaksi(filter_periode=periode)
        return sum(t["total"] for t in transaksi)
    
    # RESEP
    def get_all_resep(self, status=None):
        result = self.resep.copy()
        if status and status != "Semua":
            result = [r for r in result if r["status"] == status]
        return sorted(result, key=lambda x: x["tanggal"], reverse=True)
    
    def get_resep_by_pasien(self, pasien_id):
        return [r for r in self.resep if r["pasien_id"] == pasien_id]
    
    def update_status_resep(self, resep_id, status):
        resep = next((r for r in self.resep if r["id"] == resep_id), None)
        if resep:
            resep["status"] = status
            return True
        return False
    
    def add_resep(self, data):
        resep_id = f"RS{self._next_resep_id:03d}"
        self._next_resep_id += 1
        new_resep = {"id": resep_id, "status": "Menunggu", **data}
        self.resep.append(new_resep)
        return new_resep
    
    # PASIEN
    def get_all_pasien(self, search=None):
        result = self.pasien.copy()
        if search:
            result = [p for p in result if search.lower() in p["nama"].lower() or search in p.get("telp", "")]
        return result
    
    def get_pasien_by_id(self, pasien_id):
        return next((p for p in self.pasien if p["id"] == pasien_id), None)
    
    def add_pasien(self, data):
        pasien_id = f"P{self._next_pasien_id:03d}"
        self._next_pasien_id += 1
        new_pasien = {"id": pasien_id, "tgl_daftar": datetime.now().strftime("%Y-%m-%d"), **data}
        self.pasien.append(new_pasien)
        return new_pasien
    
    def update_pasien(self, pasien_id, data):
        pasien = self.get_pasien_by_id(pasien_id)
        if pasien:
            pasien.update(data)
            return pasien
        return None
    
    def delete_pasien(self, pasien_id):
        self.pasien = [p for p in self.pasien if p["id"] != pasien_id]
        return True
    
    # ALERTS
    def get_low_stock(self, threshold=10):
        return [o for o in self.obat if o["stok"] <= threshold]
    
    def get_near_expired(self, days=30):
        target_date = datetime.now() + timedelta(days=days)
        result = []
        for obat in self.obat:
            exp_date = datetime.strptime(obat["expired"], "%Y-%m-%d")
            if exp_date <= target_date:
                result.append(obat)
        return result
