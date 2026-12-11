import db_manager
import logika


def tampilkan_menu():
    print("\n=== SISTEM LAPORAN MASALAH SEKOLAH ===")
    print("1. Tambah laporan")
    print("2. Lihat semua laporan")
    print("3. Ubah laporan")
    print("4. Hapus laporan")
    print("5. Rekap status")
    print("6. Keluar")


def pilih_status():
    print("Pilihan status: Antri, Proses, Selesai")
    return input("Status: ").strip().capitalize()


def tambah_laporan(data):
    judul = input("Judul laporan: ").strip()
    lokasi = input("Lokasi kejadian: ").strip()
    deskripsi = input("Deskripsi masalah: ").strip()
    pelapor = input("Nama pelapor: ").strip()

    if not judul or not lokasi or not deskripsi or not pelapor:
        print("Semua kolom wajib diisi.")
        return data

    status = pilih_status()
    return logika.tambah_data(data, judul, lokasi, deskripsi, pelapor, status)


def lihat_laporan(data):
    if not data:
        print("Belum ada laporan.")
        return

    for laporan in data:
        print(
            f"{laporan['id']}. [{laporan['status']}] {laporan['judul']} "
            f"- {laporan['lokasi']} ({laporan['pelapor']})"
        )
        print(f"   {laporan['deskripsi']}")


def ubah_laporan(data):
    lihat_laporan(data)
    if not data:
        return data

    try:
        id_laporan = int(input("Masukkan ID yang akan diubah: "))
    except ValueError:
        print("ID harus berupa angka.")
        return data

    if not logika.cari_data(data, id_laporan):
        print("ID laporan tidak ditemukan.")
        return data

    judul = input("Judul baru: ").strip()
    lokasi = input("Lokasi baru: ").strip()
    deskripsi = input("Deskripsi baru: ").strip()
    pelapor = input("Nama pelapor baru: ").strip()
    status = pilih_status()

    if not judul or not lokasi or not deskripsi or not pelapor:
        print("Semua kolom wajib diisi.")
        return data

    return logika.ubah_data(
        data, id_laporan, judul, lokasi, deskripsi, pelapor, status
    )


def hapus_laporan(data):
    lihat_laporan(data)
    if not data:
        return data

    try:
        id_laporan = int(input("Masukkan ID yang akan dihapus: "))
    except ValueError:
        print("ID harus berupa angka.")
        return data

    if not logika.cari_data(data, id_laporan):
        print("ID laporan tidak ditemukan.")
        return data

    konfirmasi = input("Yakin ingin menghapus? (y/n): ").strip().lower()
    if konfirmasi == "y":
        return logika.hapus_data(data, id_laporan)

    print("Penghapusan dibatalkan.")
    return data


def main():
    data = db_manager.baca_data()

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            data = tambah_laporan(data)
            db_manager.simpan_data(data)
        elif pilihan == "2":
            lihat_laporan(data)
        elif pilihan == "3":
            data = ubah_laporan(data)
            db_manager.simpan_data(data)
        elif pilihan == "4":
            data = hapus_laporan(data)
            db_manager.simpan_data(data)
        elif pilihan == "5":
            rekap = logika.hitung_rekap(data)
            print("\nRekap Status:")
            print(f"Antri   : {rekap['Antri']}")
            print(f"Proses  : {rekap['Proses']}")
            print(f"Selesai : {rekap['Selesai']}")
        elif pilihan == "6":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
