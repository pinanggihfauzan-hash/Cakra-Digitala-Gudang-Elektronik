# Aplikasi CRUD Gudang Elektronik "Cakra Digitala"

from tabulate import tabulate
from datetime import datetime
import re

## Dataset Gudang elektronik
tabel_gudang = [
    {
        "id": 1,
        "kode_barang": "TV-SAM-55",
        "nama_barang": "Samsung Smart TV 55 inch",
        "kategori": "Televisi",
        "stok": 12,
        "harga_satuan": 8500000,
        "lokasi_rak": "A1-01",
        "tanggal_masuk": "10-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 2,
        "kode_barang": "LP-LNV-14",
        "nama_barang": "Lenovo ThinkPad E14",
        "kategori": "Laptop",
        "stok": 8,
        "harga_satuan": 12000000,
        "lokasi_rak": "B2-03",
        "tanggal_masuk": "08-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 3,
        "kode_barang": "HP-XMI-12",
        "nama_barang": "Xiaomi Redmi Note 12",
        "kategori": "Smartphone",
        "stok": 25,
        "harga_satuan": 2800000,
        "lokasi_rak": "C1-02",
        "tanggal_masuk": "05-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 4,
        "kode_barang": "AC-DKN-1PK",
        "nama_barang": "Daikin AC Inverter 1 PK",
        "kategori": "Pendingin",
        "stok": 6,
        "harga_satuan": 5500000,
        "lokasi_rak": "D3-01",
        "tanggal_masuk": "01-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 5,
        "kode_barang": "KL-LGT-G915",
        "nama_barang": "Logitech G915 Wireless",
        "kategori": "Keyboard",
        "stok": 15,
        "harga_satuan": 3200000,
        "lokasi_rak": "E1-05",
        "tanggal_masuk": "12-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 6,
        "kode_barang": "MN-LG-27",
        "nama_barang": "LG UltraGear 27 inch 144Hz",
        "kategori": "Monitor",
        "stok": 10,
        "harga_satuan": 4200000,
        "lokasi_rak": "A2-02",
        "tanggal_masuk": "09-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 7,
        "kode_barang": "MS-LGT-G502",
        "nama_barang": "Logitech G502 Hero",
        "kategori": "Mouse",
        "stok": 30,
        "harga_satuan": 850000,
        "lokasi_rak": "E1-06",
        "tanggal_masuk": "11-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 8,
        "kode_barang": "TWS-SNY-WF",
        "nama_barang": "Sony WF-1000XM5",
        "kategori": "Audio",
        "stok": 18,
        "harga_satuan": 4300000,
        "lokasi_rak": "F2-01",
        "tanggal_masuk": "07-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 9,
        "kode_barang": "PS-SNY-5",
        "nama_barang": "Sony PlayStation 5",
        "kategori": "Konsol Game",
        "stok": 4,
        "harga_satuan": 9500000,
        "lokasi_rak": "G1-01",
        "tanggal_masuk": "03-02-2026",
        "tanggal_keluar": "-"
    },
    {
        "id": 10,
        "kode_barang": "SSD-SAM-1TB",
        "nama_barang": "Samsung 980 Pro 1TB NVMe",
        "kategori": "Storage",
        "stok": 22,
        "harga_satuan": 1850000,
        "lokasi_rak": "H3-04",
        "tanggal_masuk": "06-02-2026",
        "tanggal_keluar": "-"
    }
]

# Daftar kategori yang valid di gudang. Untuk validasi input kategori.
KATEGORI_VALID = ["Televisi", "Laptop", "Smartphone", "Pendingin",
                 "Keyboard", "Monitor", "Mouse", "Audio", "Konsol Game",
                 "Storage"]

## FUNGSI UTILITAS (HELPER)
# a. Fungsi ini membantu merubah format angka menjadi format Rupiah
def format_rupiah(angka):
    return (f"Rp {angka:,.0f}".replace(",", "."))

# b. Fungsi untuk mengubah list of dict menjadi flat list agar human readable
def format_tabel(data):
    headers = ["ID", "Kode Barang", "Nama Barang", "Kategori", "Stok", "Harga Satuan", "Lokasi Rak",
               "Tgl Masuk", "Tgl Keluar"]
    rows = []
    for item in data:
        rows.append([
            item["id"],
            item["kode_barang"],
            item["nama_barang"],
            item["kategori"],
            item["stok"],
            format_rupiah(item["harga_satuan"]),
            item["lokasi_rak"],
            item["tanggal_masuk"],
            item["tanggal_keluar"]
        ])
    return tabulate(rows, headers = headers, tablefmt="grid")

# c. Fungsi untuk mencari barang berdasarkan ID
def cari_barang_by_id(data, id_barang):
    """
    Fungsi untuk mencari barang berdasarkan ID, 
    akan mengembalikan dictionary barang jika ditemukan
    None jika tidak

    - data: Isi tabel_gudang
    - id_barang: Angka ID yang ingin dicari
    """
    for barang in data:
        if barang["id"] == id_barang:
            return barang
        
    return None

# d. Fungsi untuk membuat ID baru secara otomatis (ID terakhir + 1)
def generate_id_baru(data):
    if len(data) == 0:
        return 1
    id_terakhir = max(item["id"] for item in data)
    return id_terakhir + 1

# Fungsi Validasi Input User
def validasi_input_teks(prompt):
    """ Validasi input teks: TIDAK BOLEH KOSONG."""
    while True:
        nilai = input(prompt).strip()
        if nilai.lower() == "batal":
            return None
        if nilai == "":
            print("   ❌ Input tidak boleh kosong! (ketik 'batal' untuk membatalkan)\n")
            continue
        return nilai
    
def validasi_input_kode_barang(prompt):
    """ 
    Validasi kode barang menggunakan Regex (Regular Expression).
    Format yang Valid: 2-3 huruf - 2-3 huruf - huruf/angka
    Contoh valid: TV-SAM-55, KL-LGT-G915, AC-DKN-1PK
    """
    # Pola regex untuk kode barang
    pola_kode = r'^[A-Z]{2,3}-[A-Z]{2,3}-[A-Z0-9]+$'

    while True:
        nilai = input(prompt).strip()
        if nilai.lower() == "batal":
            return None
        
        nilai_upper = nilai.upper()

        if re.match(pola_kode, nilai_upper):
            return nilai_upper
        else:
            print("   ❌ Format kode barang salah!")
            print("      Format: XX-XXX-XX (contoh: TV-SAM-55, KL-LGT-G915)")
            print("      (ketik 'batal' untuk membatalkan)\n")
            continue


def validasi_input_angka(prompt, min_nilai=0):
    """Validasi input angka: harus integer >= min_nilai=0."""
    while True:
        nilai = input(prompt).strip()
        if nilai.lower() == "batal":
            return None
        if not nilai.isdigit():
            print(f"   ❌ Harus berupa angka! (ketik 'batal' untuk membatalkan)\n")
            continue
        angka = int(nilai)
        if angka < min_nilai:
            print(f"   ❌ Angka minimal {min_nilai}! (ketik 'batal' untuk membatalkan)\n")
            continue
        return angka
    
def validasi_input_kategori(prompt):
    """Validasi input kategori: harus dari daftar yang tersedia."""
    while True:
        # Menampilkan daftar kategori yang valid
        print("\n   Kategori tersedia:")
        i = 1
        for kat in KATEGORI_VALID:
            print(f"   {i}. {kat}")
            i = i + 1

        nilai = input(prompt).strip()
        if nilai.lower() == "batal":
            return None
        
        # Cara 1: User memasukan nomor kategori
        if nilai.isdigit():
            nomor = int(nilai)
            if 1 <= nomor <= len(KATEGORI_VALID):
                return KATEGORI_VALID[nomor -1]
            else:
                print(f"   ❌ Nomor harus antara 1-{len(KATEGORI_VALID)}!\n")
                continue

        # Cara 2: User mengetik nama kategori langsung
        for kat in KATEGORI_VALID:
            if nilai.lower() == kat.lower():
                return kat
        
        print("   ❌ Kategori tidak valid! Pilih nomor atau ketik nama kategori.\n")

def validasi_input_konfirmasi(prompt):
    """Validasi input konfirmasi: harus y atau n."""
    while True:
        nilai = input(prompt).strip().lower()
        if nilai in ["y", "n"]:
            return nilai
        print("   ❌ Masukkan 'y' untuk Ya atau 'n' untuk Tidak!\n")

def validasi_input_lokasi_rak(prompt):
    """
    Validasi lokasi rak menggunakan Regex (regular Expression).
    Format yang valid: 1 huruf + 1 angka + strip + 2 angka
    Contoh valid: A1-01, B3-12, C2-05
    """
    # Pola regex untuk lokasi rak
    pola_rak = r'^[A-Z][0-9]-[0-9]{2}$'

    while True:
        nilai = input(prompt).strip()
        if nilai.lower() == "batal":
            return None
        
        nilai_upper = nilai.upper()

        if re.match(pola_rak, nilai_upper):
            return nilai_upper
        else:
            print("   ❌ Format lokasi rak salah!")
            print("      Format: [Zona][Rak]-[Slot] (contoh: A1-01, B2-03)")
            print("      (ketik 'batal' untuk membatalkan)\n")
            continue


def validasi_input_tanggal(prompt):
    """Validasi input tanggal: harus format DD-MM-YYYY dan tanggal harus benar-benar ada.
    Contoh valid  : 17-02-2026
    Contoh invalid: 30-02-2026 (Februari tidak punya tanggal 30)
    Contoh invalid: abc, 2026-02-17 (format salah)
    """
    while True:
        nilai = input(prompt).strip()
        if nilai.lower() == "batal":
            return None

        # Coba parsing tanggal menggunakan datetime.strptime
        # Jika format salah atau tanggal tidak ada, akan muncul ValueError
        try:
            tgl_parsed = datetime.strptime(nilai, "%d-%m-%Y")
            # Kembalikan sebagai string format DD-MM-YYYY
            return tgl_parsed.strftime("%d-%m-%Y")
        except ValueError:
            print("   ❌ Format tanggal salah! Gunakan DD-MM-YYYY (contoh: 17-02-2026)")
            print("      (ketik 'batal' untuk membatalkan)\n")
            continue

## Menampilkan Menu Utama
def show_main_menu():
    message = """
    SISTEM MANAJEMEN GUDANG - CAKRA DIGITALA

    List Menu:
    1. Menampilkan Daftar Barang
    2. Menambah Barang Baru
    3. Menghapus Barang
    4. Update Stok Barang
    5. Filter Data Gudang
    6. Exit Program
"""
    print(message)

## Fungsi READ (Menampilkan Daftar Barang)
def read_data_gudang(data_gudang, format):
    if len(data_gudang) == 0:
        print("\n⚠  Data gudang kosong. Belum ada barang yang terdaftar.")
        return

    print("\n📦 DAFTAR BARANG GUDANG CAKRA DIGITALA")
    print(f"   Total: {len(data_gudang)} barang terdaftar\n")
    print(format(data_gudang))

## Fungsi Create (Menambah Barang Baru)
def tambah_barang(data_gudang):
    print("   TAMBAH BARANG BARU")
    print("══════════════════════════════════")
    print("   (Ketik 'batal' kapan saja untuk membatalkan)\n")

    # --- Input dengan validasi while loop ---
    kode_barang = validasi_input_kode_barang(" Masukan kode barang: ")
    if kode_barang is None:
        print("\n   ⛔ Penambahan barang dibatalkan.")
        return

    nama_barang = validasi_input_teks(" Masukan nama barang: ")
    if nama_barang is None:
        print("\n   ⛔ Penambahan barang dibatalkan.")
        return
    
    kategori = validasi_input_kategori(" Pilih kategori (nomor/nama): ")
    if kategori is None:
        print("\n   ⛔ Penambahan barang dibatalkan.")
        return
    
    stok = validasi_input_angka("   Masukkan Stok Awal      : ", min_nilai=0)
    if stok is None:
        print("\n   ⛔ Penambahan barang dibatalkan.")
        return
    
    harga_satuan = validasi_input_angka(" Masukan harga satuan: ", min_nilai=1)
    if harga_satuan is None:
        print("\n   ⛔ Penambahan barang dibatalkan.")
        return
    
    lokasi_rak = validasi_input_lokasi_rak(" Masukan lokasi rak: ")
    if lokasi_rak is None:
        print("\n   ⛔ Penambahan barang dibatalkan.")
        return
    
    tanggal_masuk = validasi_input_tanggal(" Masukan tanggal masuk (DD-MM-YYYY): ")
    if tanggal_masuk is None:
        print("\n   ⛔ Penambahan barang dibatalkan.")
        return
    
    # --- Ringkasan sebelum konfirmasi ---
    id_baru = generate_id_baru(data_gudang)

    print("\n   --- Ringkasan Data Barang Baru ---")
    print(f"   ID            : {id_baru}")
    print(f"   Kode Barang   : {kode_barang}")
    print(f"   Nama Barang   : {nama_barang}")
    print(f"   Kategori      : {kategori}")
    print(f"   Stok          : {stok}")
    print(f"   Harga Satuan  : {format_rupiah(harga_satuan)}")
    print(f"   Lokasi Rak    : {lokasi_rak}")
    print(f"   Tanggal Masuk : {tanggal_masuk}")

     # --- Konfirmasi ---
    konfirmasi = validasi_input_konfirmasi("\n   Simpan data ini? (y/n): ")
    if konfirmasi == "y":
        barang_baru = {
            "id": id_baru,
            "kode_barang": kode_barang,
            "nama_barang": nama_barang,
            "kategori": kategori,
            "stok": stok,
            "harga_satuan": harga_satuan,
            "lokasi_rak": lokasi_rak,
            "tanggal_masuk": tanggal_masuk,
            "tanggal_keluar": "-"
        }
        data_gudang.append(barang_baru)
        print(f"\n   ✅ Barang '{nama_barang}' berhasil ditambahkan dengan ID {id_baru}!")
    else:
        print("\n   ⛔ Penambahan barang dibatalkan.")

## Fungsi Delete (Menghapus Barang)
def hapus_barang(data_gudang):
    print("   HAPUS BARANG")
    print("══════════════════════════════════\n")

    if len(data_gudang) == 0:
        print("   ⚠  Data gudang kosong. Tidak ada barang untuk dihapus.")
        return

    # Untuk menampilkan tabel
    print(format_tabel(data_gudang))

    # Input ID dengan validasi
    id_hapus = validasi_input_angka("Masukan ID barang yang ingin dihapus: ", min_nilai=1)
    if id_hapus is None:
        print(f"   ⛔ Penghapusan dibatalkan.")
        return

    # Cari barang yang akan dihapus berdasarkan ID barang
    barang = cari_barang_by_id(data_gudang, id_hapus)
    
    # Cek apakah barang ditemukan
    if barang is None:
        print(f"   ❌ Barang dengan ID {id_hapus} tidak ditemukan!.")
        return
    
    # Menampilkan detail barang yang akan dihapus
    print(f"\n   --- Barang yang akan dihapus ---")
    print(f"   ID            : {barang['id']}")
    print(f"   Kode Barang   : {barang['kode_barang']}")
    print(f"   Nama Barang   : {barang['nama_barang']}")
    print(f"   Kategori      : {barang['kategori']}")
    print(f"   Stok          : {barang['stok']}")

    # Konfirmasi penghapusan barang
    konfirmasi = validasi_input_konfirmasi(" Yakin ingin menghapus barang ini? (y/n): ")
    if konfirmasi == "y":
        data_gudang.remove(barang)
        print(f" ✅ Barang '{barang['nama_barang']}' berhasil dihapus!")
    else:
         print("\n   ⛔ Penghapusan dibatalkan.")

## Fungsi Update (Update Stok Barang)
def update_stok(data_gudang):
    print("   UPDATE STOK BARANG")
    print("══════════════════════════════════\n")

    if len(data_gudang) == 0:
        print("   ⚠  Data gudang kosong. Tidak ada barang untuk diupdate.")
        return
    
    # Menampilkan tabel
    print(format_tabel(data_gudang))

    # Input ID dengan validasi
    id_update = validasi_input_angka(f" Masukan ID Barang yang ingin diupdate: ", min_nilai=1)
    if id_update is None:
        print("\n   ⛔ Update dibatalkan.")
        return
    
    # Cari barang dan validasi keberadaan
    barang = cari_barang_by_id(data_gudang, id_update)
    if barang is None:
        print(f" ❌ Barang dengan ID {id_update} tidak ditemukan! ")
        return
    
    # Menampilkan info barang saat ini
    print(f"\n    --- Barang ditemukan ---")
    print(f"   Nama Barang   : {barang['nama_barang']}")
    print(f"   Stok saat ini : {barang['stok']}")

    # Pilih jenis update dengan validasi
    print("\n   Jenis Update:")
    print("   1. Tambah Stok (Barang Masuk)")
    print("   2. Kurangi Stok (Barang Keluar)")

    while True:
        jenis = input("\n  Pilih jenis update (1/2): ").strip()
        if jenis.lower == "batal":
            print("\n  ⛔ Update dibatalkan.")
            return
        if jenis in ["1","2"]:
            break
        print("   ❌ Pilih 1 atau 2! (ketik 'batal' untuk membatalkan)")
    
    if jenis == "1":
        # TAMBAH STOK (Barang Masuk)
        jumlah = validasi_input_angka("  Masukan jumlah barang yang masuk: ", min_nilai=1)
        if jumlah is None:
            print("\n   ⛔ Update dibatalkan.")
            return
        
        stok_lama = barang["stok"]
        stok_baru = stok_lama + jumlah

        # Ringkasan penambahan stok_lama + jumlah
        print(f"\n   Stok Lama  : {stok_lama}")
        print(f"   Ditambah   : +{jumlah}")
        print(f"   Stok Baru  : {stok_baru}")

        konfirmasi = validasi_input_konfirmasi("\n  Konfirmasi update? (y/n): ")
        if konfirmasi == "y":
            tgl_masuk_update = validasi_input_tanggal("  Masukan Tanggal Masuk (DD-MM-YYYY): ")
            if tgl_masuk_update is None:
                print("\n   ⛔ Update dibatalkan.")
                return
            barang["stok"] = stok_baru
            barang["tanggal_masuk"] = tgl_masuk_update
            print(f"\n  ✅ Stok '{barang['nama_barang']}' berhasil diupdate menjadi {stok_baru}! ")
            print(f"   Tanggal masuk diperbaharui: {barang['tanggal_masuk']}")
        else:
            print("\n   ⛔ Update stok dibatalkan.")

    elif jenis == "2":
        # KURANGI STOK (Barang Keluar)
        jumlah = validasi_input_angka(" Masukan jumlah barang yang keluar: ", min_nilai=1)
        if jumlah is None:
            print("\n   ⛔ Update dibatalkan.")
            return
        
        stok_lama = barang["stok"]

        # Validasi apakah stok mencukupi
        if jumlah > stok_lama:
            print(f"   ❌ Stok tidak mencukupi! Stok saat ini hanya {stok_lama}.")
            return
        
        stok_baru = stok_lama - jumlah

        print(f"\n  Stok Lama: {stok_lama}")
        print(f"    Dikurangi: -{jumlah}")
        print(f"    Stok Baru: {stok_baru}")

        konfirmasi = validasi_input_konfirmasi(f"\n   Konfirmasi Update? (y/n): ")
        if konfirmasi == "y":
            tgl_keluar_update = validasi_input_tanggal("  Masukan Tanggal Keluar (DD-MM-YYYY): ")
            if tgl_keluar_update is None:
                print("\n   ⛔ Update dibatalkan.")
                return
            barang["stok"] = stok_baru
            barang["tanggal_keluar"] = tgl_keluar_update
            print(f"\n  ✅ Stok '{barang['nama_barang']}' berhasil diupdate menjadi {stok_baru}! ")
            print(f"   Tanggal keluar diperbaharui: {barang['tanggal_keluar']}")
        else:
            print("\n   ⛔ Update stok dibatalkan.")

## Fungsi Filter (Memfilter Barang berdasarkan kriteria)
def filter_barang(data_gudang):
    print("   FILTER BARANG")
    print("══════════════════════════════════\n")

    if len(data_gudang) == 0:
        print("  ⚠  Data gudang kosong. Tidak ada barang untuk difilter. ")
        return
    
    # Menampilkan pilihan filter
    print("   Filter berdasarkan:")
    print("   1. Kategori")
    print("   2. Stok Menipis")

    # Validasi input pilihan filter
    while True:
        pilihan = input("\n   Pilih jenis filter (1/2): ").strip()
        if pilihan.lower() == "batal":
            print("\n   ⛔ Filter dibatalkan.")
            return
        if pilihan in ["1", "2"]:
            break
        print("   ❌ Pilih 1, atau 2! (ketik 'batal' untuk membatalkan)")

    # Filter 1 berdasarkan kategori
    if pilihan == "1":
        # tampilkan daftar kategori yang tersedia
        kategori = validasi_input_kategori("   Pilih Kategori (nomor/nama): ")
        if kategori is None:
            print("\n   ⛔ Filter dibatalkan.")
            return
        
        hasil = []
        for barang in data_gudang:
            if barang["kategori"] == kategori:
                hasil.append(barang)
        
        if len(hasil) == 0:
            print(f"\n   ⚠  Tidak ada barang dengan kategori '{kategori}'.")
        else:
             print(f"\n   📋 Hasil Filter: Kategori '{kategori}' ({len(hasil)} barang)\n")
             print(format_tabel(hasil))

        # Filter 2 berdasarkan stok menipis
    elif pilihan == "2":
        batas = validasi_input_angka("   Masukkan batas stok (tampilkan barang ≤ angka ini): ", min_nilai=1)
        if batas is None:
            print("\n   ⛔ Filter dibatalkan.")
            return
        
        hasil = []
        for barang in data_gudang:
            if barang["stok"] <= batas:
                hasil.append(barang)

        if len(hasil) == 0:
            print(f"\n   ⚠  Tidak ada barang dengan stok ≤ {batas}.")
        else:
            print(f"\n   📋 Hasil Filter: Stok ≤ {batas} ({len(hasil)} barang)\n")
            print(format_tabel(hasil))


         







## Fungsi Utama (semua logika menu ada disini)
def main():
    while True:
        show_main_menu()

        response_input = input("Masukan angka menu yang ingin dijalankan: ")

        if response_input == "1":
            # Menampilkan data (READ)
            read_data_gudang(data_gudang = tabel_gudang, format = format_tabel)

        elif response_input == "2":
            # Menambah data baru (CREATE)
            tambah_barang(data_gudang=tabel_gudang)

        elif response_input == "3":
            # Menghapus data gudang (DELETE)
            hapus_barang(data_gudang=tabel_gudang)

        elif response_input == "4":
            # Update stock barang (UPDATE)
            update_stok(data_gudang=tabel_gudang)

        elif response_input == "5":
            # Filter data gudang (FILTER)
            filter_barang(data_gudang=tabel_gudang)

        elif response_input == "6":
            # Keluar menu (Exit)
            print(f" Terima kasih telah menggunakan Sistem Gudang Cakra Digitala!")
            print(" Sampai Jumpa!\n")
            break

        else:
            print("Error, Input Invalid! Silahkan Pilih Menu 1-5.")

# Menjalankan Program
main()

