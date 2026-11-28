# ==================================================
# SISTEM PENJUALAN PULSA DAN PAKET DATA
# SIMULASI MENU USSD MULTI-PROVIDER
# ==================================================

provider = {
    "1": {
        "nama": "Telkomsel",
        "ussd": "*888#",
        "prefix": ("0811", "0812", "0813", "0821", "0822", "0823", "0851")
    },
    "2": {
        "nama": "Indosat",
        "ussd": "*888#",
        "prefix": ("0814", "0815", "0816", "0855", "0856", "0857", "0858")
    },
    "3": {
        "nama": "XL",
        "ussd": "*808#",
        "prefix": ("0817", "0818", "0819", "0859", "0877", "0878")
    },
    "4": {
        "nama": "Tri",
        "ussd": "*123#",
        "prefix": ("0895", "0896", "0897", "0898", "0899")
    }
}

produk = [
    {"kode": "T1", "provider": "Telkomsel", "nama": "Pulsa 10.000", "jenis": "Pulsa", "harga": 12000, "masa_aktif": 30},
    {"kode": "T2", "provider": "Telkomsel", "nama": "Paket Data 5 GB", "jenis": "Paket Data", "harga": 25000, "masa_aktif": 30},

    {"kode": "I1", "provider": "Indosat", "nama": "Pulsa 10.000", "jenis": "Pulsa", "harga": 11500, "masa_aktif": 30},
    {"kode": "I2", "provider": "Indosat", "nama": "Paket Data 10 GB", "jenis": "Paket Data", "harga": 30000, "masa_aktif": 30},

    {"kode": "X1", "provider": "XL", "nama": "Pulsa 10.000", "jenis": "Pulsa", "harga": 12000, "masa_aktif": 30},
    {"kode": "X2", "provider": "XL", "nama": "Paket Data 5 GB", "jenis": "Paket Data", "harga": 28000, "masa_aktif": 30},

    {"kode": "R1", "provider": "Tri", "nama": "Pulsa 10.000", "jenis": "Pulsa", "harga": 11000, "masa_aktif": 30},
    {"kode": "R2", "provider": "Tri", "nama": "Paket Data 10 GB", "jenis": "Paket Data", "harga": 27000, "masa_aktif": 30}
]

transaksi = []
kategori = ("Pulsa", "Paket Data")
kode_produk = {p["kode"] for p in produk}

ringkasan = {
    "Telkomsel": 0,
    "Indosat": 0,
    "XL": 0,
    "Tri": 0
}

nomor_transaksi = 1

def garis():
    print("=" * 45)


def judul(teks):
    print("\n")
    garis()
    print(teks.center(45))
    garis()

def input_angka(pesan, minimal=1):
    while True:
        try:
            angka = int(input(pesan))

            if angka < minimal:
                print("Angka minimal adalah", minimal)
            else:
                return angka

        except ValueError:
            print("Input harus berupa angka!")

def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks:
            return teks

        print("Input tidak boleh kosong!")

def konfirmasi(pesan):
    while True:
        jawaban = input(pesan + " (y/n): ").strip().lower()

        if jawaban == "y":
            return True

        elif jawaban == "n":
            return False

        else:
            print("Masukkan hanya y atau n!")

def validasi_nomor(nomor, nama_provider):
    if not nomor.isdigit():
        return False

    if not nomor.startswith("08"):
        return False

    if not 10 <= len(nomor) <= 13:
        return False

    for data in provider.values():
        if data["nama"] == nama_provider:
            for prefix in data["prefix"]:
                if nomor.startswith(prefix):
                    return True

    return False

def input_nomor(nama_provider):
    while True:
        nomor = input("Masukkan nomor HP tujuan: ").strip()

        if validasi_nomor(nomor, nama_provider):
            return nomor

        print("Nomor tidak valid atau bukan nomor", nama_provider)
        print("Silakan periksa kembali nomor tujuan!")

def cari_produk(kode):
    for p in produk:
        if p["kode"] == kode.upper():
            return p

    return None

def tampilkan_produk(nama_provider, jenis=None):
    judul("DAFTAR PRODUK " + nama_provider.upper())

    ditemukan = False

    for p in produk:
        if p["provider"] == nama_provider:

            if jenis is None or p["jenis"] == jenis:
                print("Kode       :", p["kode"])
                print("Nama       :", p["nama"])
                print("Jenis      :", p["jenis"])
                print("Harga      : Rp", p["harga"])
                print("Masa Aktif :", p["masa_aktif"], "hari")
                garis()
                ditemukan = True

    if not ditemukan:
        print("Produk belum tersedia.")

def beli_produk(nama_provider, jenis):
    global nomor_transaksi

    tampilkan_produk(nama_provider, jenis)

    tersedia = [
        p for p in produk
        if p["provider"] == nama_provider
        and p["jenis"] == jenis
    ]

    if not tersedia:
        return

    nomor_hp = input_nomor(nama_provider)

    kode = input_teks("Masukkan kode produk: ").upper()

    item = cari_produk(kode)

    if item is None:
        print("Kode produk tidak ditemukan!")
        return

    if item["provider"] != nama_provider or item["jenis"] != jenis:
        print("Produk tidak sesuai dengan provider atau kategori!")
        return

    judul("KONFIRMASI PEMBELIAN")

    print("Provider   :", nama_provider)
    print("Nomor HP   :", nomor_hp)
    print("Produk     :", item["nama"])
    print("Harga      : Rp", item["harga"])
    print("Masa Aktif :", item["masa_aktif"], "hari")

    if not konfirmasi("Apakah pembelian ingin dilanjutkan?"):
        print("Pembelian dibatalkan!")
        return

    data = {
        "id": nomor_transaksi,
        "provider": nama_provider,
        "nomor_hp": nomor_hp,
        "kode": item["kode"],
        "produk": item["nama"],
        "jenis": item["jenis"],
        "harga": item["harga"],
        "masa_aktif": item["masa_aktif"]
    }

    transaksi.append(data)
    nomor_transaksi += 1
    ringkasan[nama_provider] += item["harga"]

    judul("PEMBELIAN BERHASIL")

    print("Nomor Transaksi :", data["id"])
    print("Provider        :", data["provider"])
    print("Nomor HP        :", data["nomor_hp"])
    print("Produk          :", data["produk"])
    print("Harga           : Rp", data["harga"])
    print("Masa Aktif      :", data["masa_aktif"], "hari")

def riwayat_transaksi():
    judul("RIWAYAT TRANSAKSI")

    if not transaksi:
        print("Belum ada transaksi!")
        return

    for data in transaksi:
        print("ID          :", data["id"])
        print("Provider    :", data["provider"])
        print("Nomor HP    :", data["nomor_hp"])
        print("Produk      :", data["produk"])
        print("Harga       : Rp", data["harga"])
        print("Masa Aktif  :", data["masa_aktif"], "hari")
        garis()

def ubah_transaksi():
    riwayat_transaksi()

    if not transaksi:
        return

    id_data = input_angka("Masukkan ID transaksi: ")

    for data in transaksi:
        if data["id"] == id_data:

            judul("UBAH NOMOR TRANSAKSI")

            print("Nomor lama:", data["nomor_hp"])

            nomor_baru = input_nomor(data["provider"])

            print("Nomor baru:", nomor_baru)

            if konfirmasi("Simpan perubahan transaksi?"):
                data["nomor_hp"] = nomor_baru
                print("Transaksi berhasil diperbarui!")
            else:
                print("Perubahan dibatalkan!")

            return

    print("ID transaksi tidak ditemukan!")

def hapus_transaksi():
    riwayat_transaksi()

    if not transaksi:
        return

    id_data = input_angka("Masukkan ID transaksi: ")

    for data in transaksi:
        if data["id"] == id_data:

            if konfirmasi("Yakin ingin menghapus transaksi ini?"):

                transaksi.remove(data)

                ringkasan[data["provider"]] -= data["harga"]

                print("Transaksi berhasil dihapus!")

            else:
                print("Penghapusan transaksi dibatalkan!")

            return

    print("ID transaksi tidak ditemukan!")

def kelola_produk(nama_provider):
    while True:
        judul("KELOLA PRODUK " + nama_provider.upper())

        print("1. Tambah Produk")
        print("2. Lihat Produk")
        print("3. Ubah Produk")
        print("4. Hapus Produk")
        print("0. Kembali")

        pilih = input_angka("Pilih menu: ", 0)

        if pilih == 1:

            judul("TAMBAH PRODUK")

            kode = input_teks("Kode produk baru: ").upper()

            if kode in kode_produk:
                print("Kode produk sudah digunakan!")
                continue

            nama = input_teks("Nama produk: ")

            print("1. Pulsa")
            print("2. Paket Data")

            jenis_pilih = input_angka("Pilih jenis: ")

            if jenis_pilih not in (1, 2):
                print("Jenis produk tidak tersedia!")
                continue

            jenis = kategori[jenis_pilih - 1]

            harga = input_angka("Masukkan harga: ")
            masa_aktif = input_angka("Masa aktif (hari): ")

            print("\nKONFIRMASI PRODUK")
            print("Kode       :", kode)
            print("Nama       :", nama)
            print("Provider   :", nama_provider)
            print("Jenis      :", jenis)
            print("Harga      : Rp", harga)
            print("Masa Aktif :", masa_aktif, "hari")

            if konfirmasi("Tambahkan produk ini?"):

                produk.append({
                    "kode": kode,
                    "provider": nama_provider,
                    "nama": nama,
                    "jenis": jenis,
                    "harga": harga,
                    "masa_aktif": masa_aktif
                })

                kode_produk.add(kode)

                print("Produk berhasil ditambahkan!")

            else:
                print("Penambahan produk dibatalkan!")

        elif pilih == 2:
            tampilkan_produk(nama_provider)

        elif pilih == 3:

            kode = input_teks("Masukkan kode produk: ").upper()

            item = cari_produk(kode)

            if item is None or item["provider"] != nama_provider:
                print("Produk tidak ditemukan!")
                continue

            judul("UBAH PRODUK")

            print("Nama lama      :", item["nama"])
            print("Harga lama     :", item["harga"])
            print("Masa aktif lama:", item["masa_aktif"])

            harga_baru = input_angka("Harga baru: ")
            masa_baru = input_angka("Masa aktif baru (hari): ")

            print("\nPERUBAHAN PRODUK")
            print("Harga baru     :", harga_baru)
            print("Masa aktif baru:", masa_baru)

            if konfirmasi("Simpan perubahan produk?"):

                item["harga"] = harga_baru
                item["masa_aktif"] = masa_baru

                print("Produk berhasil diperbarui!")

            else:
                print("Perubahan produk dibatalkan!")

        elif pilih == 4:

            kode = input_teks("Masukkan kode produk: ").upper()

            item = cari_produk(kode)

            if item is None or item["provider"] != nama_provider:
                print("Produk tidak ditemukan!")
                continue

            print("\nProduk:", item["nama"])

            if konfirmasi("Yakin ingin menghapus produk ini?"):

                produk.remove(item)
                kode_produk.discard(kode)

                print("Produk berhasil dihapus!")

            else:
                print("Penghapusan produk dibatalkan!")

        elif pilih == 0:
            break

        else:
            print("Pilihan tidak tersedia!")

def laporan():
    judul("LAPORAN PENJUALAN")

    print("Jumlah transaksi:", len(transaksi))
    garis()

    total = 0

    for nama_provider in ringkasan:
        print(nama_provider, ": Rp", ringkasan[nama_provider])
        total += ringkasan[nama_provider]

    garis()

    print("TOTAL PENDAPATAN: Rp", total)

    print("\nPOLA JUMLAH TRANSAKSI")

    for baris in range(1, len(transaksi) + 1):
        for kolom in range(baris):
            print("*", end="")

        print()

def menu_utama(nama_provider):
    while True:

        judul("MENU " + nama_provider.upper())

        print("1. Beli Pulsa")
        print("2. Beli Paket Data")
        print("3. Lihat Semua Produk")
        print("4. Cari Produk")
        print("5. Riwayat Transaksi")
        print("6. Ubah Transaksi")
        print("7. Hapus Transaksi")
        print("8. Laporan Penjualan")
        print("9. Kelola Produk (Admin)")
        print("0. Kembali ke Pilihan Provider")

        pilihan = input_angka("Masukkan pilihan: ", 0)

        if pilihan == 1:
            beli_produk(nama_provider, kategori[0])

        elif pilihan == 2:
            beli_produk(nama_provider, kategori[1])

        elif pilihan == 3:
            tampilkan_produk(nama_provider)

        elif pilihan == 4:

            kode = input_teks("Masukkan kode produk: ").upper()

            item = cari_produk(kode)

            if item and item["provider"] == nama_provider:
                print("Produk ditemukan:", item["nama"])
                print("Harga: Rp", item["harga"])
                print("Masa aktif:", item["masa_aktif"], "hari")
            else:
                print("Produk tidak ditemukan!")

        elif pilihan == 5:
            riwayat_transaksi()

        elif pilihan == 6:
            ubah_transaksi()

        elif pilihan == 7:
            hapus_transaksi()

        elif pilihan == 8:
            laporan()

        elif pilihan == 9:
            kelola_produk(nama_provider)

        elif pilihan == 0:
            break

        else:
            print("Pilihan tidak tersedia!")

def pilih_provider():

    judul("PILIH PROVIDER")

    for kode, data in provider.items():
        print(kode + ".", data["nama"])

    pilihan = input("Pilih provider: ").strip()

    if pilihan not in provider:
        print("Provider tidak tersedia!")
        return None

    data = provider[pilihan]

    print("\nProvider:", data["nama"])
    print("Kode USSD:", data["ussd"])

    kode = input("Masukkan kode USSD: ").strip()

    if kode != data["ussd"]:
        print("Kode USSD salah!")
        return None

    print("Kode USSD berhasil!")
    return data["nama"]

def program():

    while True:

        nama_provider = pilih_provider()

        if nama_provider is None:
            if konfirmasi("Coba pilih provider kembali?"):
                continue
            else:
                break

        menu_utama(nama_provider)

        if not konfirmasi("Kembali ke pilihan provider?"):
            break

    print("\nTerima kasih telah menggunakan program!")

print("SISTEM PENJUALAN PULSA DAN PAKET DATA")

if konfirmasi("Jalankan program sekarang?"):
    program()
else:
    print("Program dibatalkan.")
