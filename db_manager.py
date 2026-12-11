import json


NAMA_FILE = "data.json"


def baca_data():
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            print("Format data.json tidak valid. Data baru akan digunakan.")
            return []
    except FileNotFoundError:
        print("data.json tidak ditemukan. Data awal dibuat otomatis.")
        return []
    except json.JSONDecodeError:
        print("data.json rusak. Data baru akan digunakan.")
        return []
    except PermissionError:
        print("data.json tidak dapat dibaca karena izin akses.")
        return []


def simpan_data(data):
    try:
        with open(NAMA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        return True
    except PermissionError:
        print("Data gagal disimpan karena izin akses ditolak.")
        return False
