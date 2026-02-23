# Aplikasi Manajemen Stok Gudang — Cakra Digitala

Aplikasi CRUD berbasis **Python (CLI)** untuk mengelola data stok barang di Gudang Elektronik **Cakra Digitala**. Ditujukan untuk penggunaan internal pegawai gudang agar pencatatan keluar-masuk barang lebih terstruktur dan efisien.

---

## Fitur Utama

| No | Menu | Fungsi CRUD | Deskripsi |
|----|------|-------------|-----------|
| 1 | Menampilkan Daftar Barang | **Read** | Menampilkan seluruh data barang dalam format tabel |
| 2 | Menambah Barang Baru | **Create** | Menambahkan barang baru ke database gudang |
| 3 | Menghapus Barang | **Delete** | Menghapus barang berdasarkan ID |
| 4 | Update Stok Barang | **Update** | Menambah/mengurangi stok (barang masuk & keluar) |
| 5 | Filter Data Gudang | **Read** | Filter berdasarkan Kategori atau Stok Menipis |
| 6 | Exit Program | — | Keluar dari aplikasi |

---

## Cara Menjalankan

**Prasyarat:** Python 3.x dan library `tabulate`

```bash
# Install dependency
pip install tabulate

# Jalankan aplikasi
python App_Gudang_Cakra_Digitala.py
```

Setelah dijalankan, akan muncul Main Menu. Pilih menu dengan memasukkan angka **1–6** sesuai kebutuhan.

> **Tips:** Setiap input memiliki validasi bawaan. Ketik `batal` kapan saja untuk membatalkan proses yang sedang berjalan.

---

## Cara Menggunakan Setiap Fitur

### Menu 1 — Menampilkan Daftar Barang (Read)

1. Ketik `1` pada Main Menu, lalu tekan Enter.
2. Seluruh data barang di gudang akan langsung ditampilkan dalam format tabel.
3. Jika data gudang kosong, akan muncul pesan peringatan.
4. Setelah tabel ditampilkan, program otomatis kembali ke Main Menu.

### Menu 2 — Menambah Barang Baru (Create)

1. Ketik `2` pada Main Menu, lalu tekan Enter.
2. Isi data barang satu per satu sesuai instruksi yang muncul:
   - **Kode Barang** — Format: `XX-XXX-XX` (contoh: `TV-SAM-55`)
   - **Nama Barang** — Nama lengkap produk
   - **Kategori** — Pilih dari daftar kategori yang tampil (ketik nomor atau nama)
   - **Stok Awal** — Jumlah unit (angka, minimal 0)
   - **Harga Satuan** — Harga per unit (angka, minimal 1)
   - **Lokasi Rak** — Format: `A1-01` (Zona + Rak - Slot)
   - **Tanggal Masuk** — Format: `DD-MM-YYYY` (contoh: `17-02-2026`)
3. Setelah semua terisi, akan muncul **ringkasan data**. Ketik `y` untuk menyimpan atau `n` untuk membatalkan.
4. ID barang akan di-generate otomatis oleh sistem.

### Menu 3 — Menghapus Barang (Delete)

1. Ketik `3` pada Main Menu, lalu tekan Enter.
2. Tabel seluruh barang akan ditampilkan.
3. Masukkan **ID barang** yang ingin dihapus.
4. Detail barang yang dipilih akan ditampilkan untuk verifikasi.
5. Ketik `y` untuk mengkonfirmasi penghapusan, atau `n` untuk membatalkan.

### Menu 4 — Update Stok Barang (Update)

1. Ketik `4` pada Main Menu, lalu tekan Enter.
2. Tabel seluruh barang akan ditampilkan.
3. Masukkan **ID barang** yang ingin diupdate stoknya.
4. Pilih jenis update:
   - Ketik `1` → **Tambah Stok** (barang masuk ke gudang)
   - Ketik `2` → **Kurangi Stok** (barang keluar dari gudang)
5. Masukkan jumlah barang masuk/keluar.
   - Untuk pengurangan: jika jumlah melebihi stok saat ini, sistem akan menolak.
6. Ringkasan perubahan stok akan ditampilkan (stok lama → stok baru).
7. Ketik `y` untuk konfirmasi, lalu masukkan **tanggal masuk/keluar** (format `DD-MM-YYYY`).

### Menu 5 — Filter Data Gudang (Filter)

1. Ketik `5` pada Main Menu, lalu tekan Enter.
2. Pilih jenis filter:
   - Ketik `1` → **Filter berdasarkan Kategori** — pilih kategori dari daftar yang tampil, lalu sistem menampilkan barang yang cocok.
   - Ketik `2` → **Filter berdasarkan Stok Menipis** — masukkan batas angka stok, lalu sistem menampilkan barang dengan stok ≤ batas tersebut.
3. Hasil filter ditampilkan dalam format tabel.

### Menu 6 — Exit Program

1. Ketik `6` pada Main Menu, lalu tekan Enter.
2. Program akan menampilkan pesan perpisahan dan berhenti.

---

## Struktur Data Barang

Setiap barang memiliki atribut berikut:

| Field | Contoh | Keterangan |
|-------|--------|------------|
| `id` | 1 | Auto-generated |
| `kode_barang` | TV-SAM-55 | Format: XX-XXX-XX (divalidasi regex) |
| `nama_barang` | Samsung Smart TV 55 inch | Nama lengkap produk |
| `kategori` | Televisi | Dipilih dari 10 kategori tersedia |
| `stok` | 12 | Jumlah unit di gudang |
| `harga_satuan` | Rp 8.500.000 | Harga per unit |
| `lokasi_rak` | A1-01 | Format: [Zona][Rak]-[Slot] (divalidasi regex) |
| `tanggal_masuk` | 10-02-2026 | Format DD-MM-YYYY |
| `tanggal_keluar` | - | Terisi saat barang keluar |

---

## Teknologi

- **Python 3** — bahasa pemrograman utama
- **tabulate** — menampilkan data dalam format tabel
- **datetime** — validasi format tanggal
- **re (regex)** — validasi format kode barang dan lokasi rak
