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


def input_bahan_manual():
    """Meminta input bahan makanan secara manual beserta kondisi kemasan & masa simpan."""
    print("\n--- INPUT BAHAN MAKANAN MANUAL ---")
    while True:
        nama_bahan = input("Masukkan nama bahan makanan (contoh: Sosis): ").strip()
        if nama_bahan:
            break
        print("Nama bahan tidak boleh kosong!")

    print("\nPilih kondisi kemasan bahan makanan:")
    print("  1. Masih Tersegel")
    print("  2. Sudah Dibuka")
    while True:
        pilih_kemasan = input("Pilih kondisi kemasan (1/2): ").strip()
        if pilih_kemasan == "1":
            status_kemasan = "Masih Tersegel"
            break
        elif pilih_kemasan == "2":
            status_kemasan = "Sudah Dibuka"
            break
        print("Input tidak valid! Pilih 1 untuk Masih Tersegel atau 2 untuk Sudah Dibuka.")

    while True:
        tempat_simpan = input(
            "Masukkan jenis penyimpanan (contoh: Kulkas, Freezer, Suhu Ruang): "
        ).strip()
        if tempat_simpan:
            break
        print("Jenis penyimpanan tidak boleh kosong!")

    print("\nPilih satuan lama simpan:")
    print("  1. Hari")
    print("  2. Minggu")
    print("  3. Bulan")
    print("  4. Tidak pernah kedaluwarsa")
    while True:
        pilih_satuan = input("Pilih satuan (1-4): ").strip()
        if pilih_satuan == "4":
            aturan_durasi = None
            label_durasi = "Tidak pernah kedaluwarsa"
            break
        elif pilih_satuan in ("1", "2", "3"):
            peta_satuan = {"1": "hari", "2": "minggu", "3": "bulan"}
            satuan = peta_satuan[pilih_satuan]
            while True:
                nilai_str = input(f"Masukkan lama simpan dalam {satuan} (angka > 0): ").strip()
                if nilai_str.isdigit() and int(nilai_str) > 0:
                    nilai = int(nilai_str)
                    aturan_durasi = (satuan, nilai)
                    label_durasi = f"{nilai} {satuan}"
                    break
                print("Masukkan angka bulat positif yang valid!")
            break
        print("Pilihan satuan tidak valid! Masukkan 1 sampai 4.")

    catatan = input("Catatan tambahan (opsional, tekan Enter jika kosong): ").strip()
    if not catatan:
        catatan = "Data diinput manual oleh pengguna."

    label_penyimpanan = f"{tempat_simpan} - {status_kemasan} ({label_durasi})"
    info_bahan = {
        "nama": nama_bahan,
        "keterangan": catatan,
        "status_kemasan": status_kemasan,
    }
    return info_bahan, label_penyimpanan, aturan_durasi


def jalankan_sistem():
    # Dictionary utama untuk menyimpan data bahan makanan dan tanggal kedaluwarsa
    data_bahan_kedaluwarsa = {}
    counter_id = 1

    print("=== SISTEM PELACAK KEDALUWARSA BAHAN MAKANAN ===")

    while True:
        tampilkan_menu_bahan()

        # 1. Input pilihan nomor bahan makanan (0 = manual, 1-20 = katalog)
        pilihan_raw = input(
            "Pilih nomor bahan makanan (0 = Manual, 1-20) atau 'selesai': "
        ).strip().lower()
        if pilihan_raw in ("selesai", "exit", "quit"):
            break

        if not pilihan_raw.isdigit() or (
            int(pilihan_raw) != 0 and int(pilihan_raw) not in KATALOG_BAHAN
        ):
            print("Input tidak valid! Masukkan 0 untuk input manual atau angka 1 sampai 20.")
            continue

        nomor_bahan = int(pilihan_raw)

        if nomor_bahan == 0:
            bahan, label_penyimpanan, aturan_durasi = input_bahan_manual()
            print(f"\nAnda menginput manual: {bahan['nama']} [{bahan['status_kemasan']}]")
            print(f"Penyimpanan: {label_penyimpanan}")
            print(f"Keterangan: {bahan['keterangan']}")
        else:
            bahan = KATALOG_BAHAN[nomor_bahan]
            print(f"\nAnda memilih: {bahan['nama']}")
            print(f"Keterangan: {bahan['keterangan']}")

            # 2. Pilih kondisi/metode penyimpanan jika ada lebih dari 1 opsi
            opsi_simpan = bahan["opsi_simpan"]
            if len(opsi_simpan) == 1:
                kode_opsi = "1"
            else:
                print("Pilih kondisi penyimpanan:")
                for k, (label, _) in opsi_simpan.items():
                    print(f"  {k}. {label}")
                kode_opsi = input(
                    f"Pilih opsi penyimpanan ({'/'.join(opsi_simpan.keys())}): "
                ).strip()
                if kode_opsi not in opsi_simpan:
                    print("Opsi penyimpanan tidak valid! Kembali ke menu.")
                    continue

            label_penyimpanan, aturan_durasi = opsi_simpan[kode_opsi]

        # 3. Input tanggal produksi
        while True:
            tgl_str = input("Masukkan tanggal produksi (format YYYY-MM-DD): ").strip()
            try:
                tgl_produksi = datetime.strptime(tgl_str, "%Y-%m-%d")
                break
            except ValueError:
                print("Format tanggal salah! Gunakan format YYYY-MM-DD (contoh: 2026-11-30).")

        # 4. Hitung tanggal kedaluwarsa & simpan ke dictionary
        tgl_kedaluwarsa = hitung_kedaluwarsa(tgl_produksi, aturan_durasi)
        tgl_kedaluwarsa_str = (
            tgl_kedaluwarsa.strftime("%Y-%m-%d")
            if tgl_kedaluwarsa is not None
            else "Tidak pernah kedaluwarsa"
        )

        key_dict = f"ITEM-{counter_id:03d}"
        data_bahan_kedaluwarsa[key_dict] = {
            "nomor_katalog": nomor_bahan if nomor_bahan != 0 else "MANUAL",
            "nama_bahan": bahan["nama"],
            "status_kemasan": bahan.get("status_kemasan", "Sesuai katalog"),
            "penyimpanan": label_penyimpanan,
            "tanggal_produksi": tgl_produksi.strftime("%Y-%m-%d"),
            "tanggal_kedaluwarsa": tgl_kedaluwarsa_str,
            "keterangan": bahan["keterangan"],
        }
        counter_id += 1

        print(f"\nTersimpan! {bahan['nama']} -> Kedaluwarsa: {tgl_kedaluwarsa_str}")

        lanjut = input("\nIngin input bahan makanan lagi? (y/n): ").strip().lower()
        if lanjut != "y":
            break

    tampilkan_data_tersimpan(data_bahan_kedaluwarsa)

    # Contoh akses langsung isi dictionary
    print("\nRingkasan Dictionary (Bahan -> Tanggal Kedaluwarsa):")
    ringkasan = {
        v["nama_bahan"]: v["tanggal_kedaluwarsa"]
        for v in data_bahan_kedaluwarsa.values()
    }
    print(ringkasan)


if __name__ == "__main__":
    jalankan_sistem()