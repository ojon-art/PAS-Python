STATUS_VALID = ("Antri", "Proses", "Selesai")


def normalisasi_status(status):
    if status not in STATUS_VALID:
        return "Antri"
    return status


def cari_data(data, id_laporan):
    for laporan in data:
        if laporan["id"] == id_laporan:
            return laporan
    return None


def tambah_data(data, judul, lokasi, deskripsi, pelapor, status):
    id_baru = 1
    if data:
        id_baru = max(laporan["id"] for laporan in data) + 1

    laporan_baru = {
        "id": id_baru,
        "judul": judul,
        "lokasi": lokasi,
        "deskripsi": deskripsi,
        "pelapor": pelapor,
        "status": normalisasi_status(status),
        "sdg": 16,
    }
    data.append(laporan_baru)
    print("Laporan berhasil ditambahkan.")
    return data


def ubah_data(data, id_laporan, judul, lokasi, deskripsi, pelapor, status):
    for laporan in data:
        if laporan["id"] == id_laporan:
            laporan["judul"] = judul
            laporan["lokasi"] = lokasi
            laporan["deskripsi"] = deskripsi
            laporan["pelapor"] = pelapor
            laporan["status"] = normalisasi_status(status)
            print("Laporan berhasil diubah.")
            return data
    print("Laporan tidak ditemukan.")
    return data


def hapus_data(data, id_laporan):
    for index, laporan in enumerate(data):
        if laporan["id"] == id_laporan:
            del data[index]
            print("Laporan berhasil dihapus.")
            return data
    print("Laporan tidak ditemukan.")
    return data


def hitung_rekap(data):
    rekap = {"Antri": 0, "Proses": 0, "Selesai": 0}
    for laporan in data:
        status = laporan.get("status", "Antri")
        if status in rekap:
            rekap[status] += 1
    return rekap
