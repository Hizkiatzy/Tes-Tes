from datetime import datetime, timedelta
import calendar


def tambah_bulan(tanggal, jumlah_bulan):
    """Menambahkan jumlah bulan ke objek date dengan aman."""
    tahun_baru = tanggal.year + (tanggal.month - 1 + jumlah_bulan) // 12
    bulan_baru = (tanggal.month - 1 + jumlah_bulan) % 12 + 1
    hari_maksimal = calendar.monthrange(tahun_baru, bulan_baru)[1]
    hari_baru = min(tanggal.day, hari_maksimal)
    return tanggal.replace(year=tahun_baru, month=bulan_baru, day=hari_baru)


# Katalog 20 bahan makanan beserta opsi penyimpanan & lama simpan
# Format durasi: ("hari", n), ("minggu", n), ("bulan", n), atau None (tidak pernah kedaluwarsa)
KATALOG_BAHAN = {
    1: {
        "nama": "Daging Ayam Mentah",
        "info_masa_simpan": "1-2 hari (kulkas) / 9-12 bulan (freezer)",
        "keterangan": "Simpan di wadah tertutup agar tidak mencemari bahan lain.",
        "opsi_simpan": {
            "1": ("Kulkas (1-2 hari)", ("hari", 2)),
            "2": ("Freezer (9-12 bulan)", ("bulan", 9)),
        },
    },
    2: {
        "nama": "Daging Sapi Segar",
        "info_masa_simpan": "3-5 hari (kulkas) / 6-12 bulan (freezer)",
        "keterangan": "Potongan besar lebih awet dibanding daging giling (1-2 hari di kulkas).",
        "opsi_simpan": {
            "1": ("Kulkas - potongan besar (3-5 hari)", ("hari", 5)),
            "2": ("Kulkas - daging giling (1-2 hari)", ("hari", 2)),
            "3": ("Freezer (6-12 bulan)", ("bulan", 6)),
        },
    },
    3: {
        "nama": "Ikan & Makanan Laut Segar",
        "info_masa_simpan": "1-2 hari (kulkas) / 3-6 bulan (freezer)",
        "keterangan": "Bersihkan isi perut sebelum disimpan agar tidak cepat membusuk.",
        "opsi_simpan": {
            "1": ("Kulkas (1-2 hari)", ("hari", 2)),
            "2": ("Freezer (3-6 bulan)", ("bulan", 3)),
        },
    },
    4: {
        "nama": "Telur Ayam",
        "info_masa_simpan": "1-2 minggu (suhu ruang) / 3-5 minggu (kulkas)",
        "keterangan": "Simpan di rak dalam kulkas (bukan di pintu kulkas agar suhu stabil).",
        "opsi_simpan": {
            "1": ("Suhu ruang (1-2 minggu)", ("minggu", 2)),
            "2": ("Kulkas (3-5 minggu)", ("minggu", 5)),
        },
    },
    5: {
        "nama": "Susu Segar / Pasteurisasi",
        "info_masa_simpan": "5-7 hari (kulkas, setelah dibuka)",
        "keterangan": "Wajib disimpan di kulkas bersuhu di bawah 4°C.",
        "opsi_simpan": {
            "1": ("Kulkas - setelah dibuka (5-7 hari)", ("hari", 7)),
        },
    },
    6: {
        "nama": "Susu UHT",
        "info_masa_simpan": "6-12 bulan (segel) / 3-5 hari (dibuka di kulkas)",
        "keterangan": "Jika sudah dibuka, tidak boleh dibiarkan di suhu ruang lebih dari 2 jam.",
        "opsi_simpan": {
            "1": ("Segel (6-12 bulan)", ("bulan", 6)),
            "2": ("Dibuka di kulkas (3-5 hari)", ("hari", 5)),
        },
    },
    7: {
        "nama": "Keju Cheddar",
        "info_masa_simpan": "3-4 minggu (kulkas, setelah dibuka) / 6 bulan (freezer)",
        "keterangan": "Bungkus rapat dengan plastic wrap agar tidak kering dan berjamur.",
        "opsi_simpan": {
            "1": ("Kulkas - setelah dibuka (3-4 minggu)", ("minggu", 4)),
            "2": ("Freezer (6 bulan)", ("bulan", 6)),
        },
    },
    8: {
        "nama": "Mentega (Butter)",
        "info_masa_simpan": "1-3 bulan (kulkas) / 6-9 bulan (freezer)",
        "keterangan": "Mentega asin (salted) lebih tahan lama dibanding tawar (unsalted).",
        "opsi_simpan": {
            "1": ("Kulkas (1-3 bulan)", ("bulan", 1)),
            "2": ("Freezer (6-9 bulan)", ("bulan", 6)),
        },
    },
    9: {
        "nama": "Roti Tawar",
        "info_masa_simpan": "3-5 hari (suhu ruang) / 1-2 minggu (kulkas)",
        "keterangan": "Bisa bertahan hingga 3 bulan jika dibekukan di dalam freezer.",
        "opsi_simpan": {
            "1": ("Suhu ruang (3-5 hari)", ("hari", 5)),
            "2": ("Kulkas (1-2 minggu)", ("minggu", 2)),
            "3": ("Freezer (hingga 3 bulan)", ("bulan", 3)),
        },
    },
    10: {
        "nama": "Sayuran Hijau (Bayam, Kangkung)",
        "info_masa_simpan": "3-5 hari (kulkas)",
        "keterangan": "Bungkus dengan tisu dapur kering dan masukkan ke wadah/plastik berlubang.",
        "opsi_simpan": {
            "1": ("Kulkas (3-5 hari)", ("hari", 5)),
        },
    },
    11: {
        "nama": "Wortel & Kentang",
        "info_masa_simpan": "2-3 minggu (wortel di kulkas) / 1-2 bulan (kentang di tempat sejuk)",
        "keterangan": "Jangan simpan kentang di kulkas karena pati bisa berubah menjadi gula.",
        "opsi_simpan": {
            "1": ("Wortel di kulkas (2-3 minggu)", ("minggu", 3)),
            "2": ("Kentang di tempat sejuk (1-2 bulan)", ("bulan", 2)),
        },
    },
    12: {
        "nama": "Bawang Merah & Bawang Putih",
        "info_masa_simpan": "1-2 bulan (suhu ruang)",
        "keterangan": "Simpan di wadah terbuka yang kering dan memiliki sirkulasi udara baik.",
        "opsi_simpan": {
            "1": ("Suhu ruang (1-2 bulan)", ("bulan", 1)),
        },
    },
    13: {
        "nama": "Beras Putih",
        "info_masa_simpan": "1-2 tahun (suhu ruang)",
        "keterangan": "Simpan di wadah kedap udara dan kering agar terhindar dari kutu beras.",
        "opsi_simpan": {
            "1": ("Suhu ruang (1-2 tahun)", ("bulan", 12)),
        },
    },
    14: {
        "nama": "Tepung Terigu",
        "info_masa_simpan": "6-8 bulan (suhu ruang) / 1 tahun (kulkas)",
        "keterangan": "Pindahkan ke stoples kedap udara setelah kemasan dibuka.",
        "opsi_simpan": {
            "1": ("Suhu ruang (6-8 bulan)", ("bulan", 6)),
            "2": ("Kulkas (1 tahun)", ("bulan", 12)),
        },
    },
    15: {
        "nama": "Minyak Goreng Sawit",
        "info_masa_simpan": "1-2 tahun (segel) / 6 bulan (setelah dibuka)",
        "keterangan": "Jauhkan dari kompor dan paparan sinar matahari langsung.",
        "opsi_simpan": {
            "1": ("Segel (1-2 tahun)", ("bulan", 12)),
            "2": ("Setelah dibuka (6 bulan)", ("bulan", 6)),
        },
    },
    16: {
        "nama": "Kecap Manis & Saus Sambal",
        "info_masa_simpan": "1 tahun (segel) / 3-6 bulan (setelah dibuka)",
        "keterangan": "Menyimpannya di kulkas akan menjaga warna dan kualitas rasa lebih lama.",
        "opsi_simpan": {
            "1": ("Segel (1 tahun)", ("bulan", 12)),
            "2": ("Setelah dibuka (3-6 bulan)", ("bulan", 3)),
        },
    },
    17: {
        "nama": "Bumbu Bubuk (Merica, Kunyit, Ketumbar)",
        "info_masa_simpan": "1-3 tahun (suhu ruang)",
        "keterangan": "Tidak beracun jika lewat, tetapi aroma dan rasanya mulai berkurang.",
        "opsi_simpan": {
            "1": ("Suhu ruang (1-3 tahun)", ("bulan", 12)),
        },
    },
    18: {
        "nama": "Gula Pasir & Garam",
        "info_masa_simpan": "Tidak pernah kedaluwarsa",
        "keterangan": "Tetap aman dikonsumsi selamanya selama tidak lembap atau terkontaminasi.",
        "opsi_simpan": {
            "1": ("Tidak pernah kedaluwarsa", None),
        },
    },
    19: {
        "nama": "Madu Murni",
        "info_masa_simpan": "Tidak pernah kedaluwarsa",
        "keterangan": "Jika mengkristal, cukup rendam botolnya di air hangat.",
        "opsi_simpan": {
            "1": ("Tidak pernah kedaluwarsa", None),
        },
    },
    20: {
        "nama": "Makanan Kaleng (Sarden, Kornet)",
        "info_masa_simpan": "2-5 tahun (segel) / 3-4 hari (setelah dibuka di kulkas)",
        "keterangan": "Pindahkan sisa makanan ke wadah plastik/kaca tertutup setelah dibuka.",
        "opsi_simpan": {
            "1": ("Segel (2-5 tahun)", ("bulan", 24)),
            "2": ("Setelah dibuka di kulkas (3-4 hari)", ("hari", 4)),
        },
    },
}


def hitung_kedaluwarsa(tgl_produksi, aturan_durasi):
    """Menghitung tanggal kedaluwarsa berdasarkan aturan durasi."""
    if aturan_durasi is None:
        return None

    satuan, nilai = aturan_durasi
    if satuan == "hari":
        return tgl_produksi + timedelta(days=nilai)
    elif satuan == "minggu":
        return tgl_produksi + timedelta(weeks=nilai)
    elif satuan == "bulan":
        return tambah_bulan(tgl_produksi, nilai)
    return None


def tampilkan_menu_bahan():
    print("\n" + "=" * 75)
    print("DAFTAR PILIHAN BAHAN MAKANAN")
    print("=" * 75)
    for no, item in KATALOG_BAHAN.items():
        print(f"{no:2d}. {item['nama']} - [{item['info_masa_simpan']}]")
    print(" 0. [Input Manual] Tambah bahan makanan sendiri (misal: Sosis)")
    print("=" * 75)


def tampilkan_data_tersimpan(data_tersimpan):
    print("\n" + "=" * 75)
    print("DATA BAHAN MAKANAN & TANGGAL KEDALUWARSA TERSIMPAN")
    print("=" * 75)
    if not data_tersimpan:
        print("Belum ada data yang tersimpan.")
    else:
        for kode, info in data_tersimpan.items():
            print(f"ID [{kode}] {info['nama_bahan']}")
            print(f" - Status Kemasan   : {info['status_kemasan']}")
            print(f" - Penyimpanan      : {info['penyimpanan']}")
            print(f" - Tanggal Produksi : {info['tanggal_produksi']}")
            print(f" - Tanggal Kedaluwarsa: {info['tanggal_kedaluwarsa']}")
            print(f" - Catatan          : {info['keterangan']}")
            print("-" * 75)

