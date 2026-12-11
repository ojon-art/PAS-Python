# PAS Pemrograman Terstruktur

## Identitas
- Nama: [Isi nama siswa]
- Kelas: X RPL
- Tema SDG: 16 - Perdamaian, Keadilan, dan Institusi yang Tangguh

## Masalah
Masyarakat sekolah memerlukan pencatatan masalah dan keluhan agar dapat ditindaklanjuti secara teratur.

## Fitur
- Menambah laporan
- Melihat laporan
- Mengubah laporan
- Menghapus laporan
- Rekap jumlah laporan berdasarkan status
- Penyimpanan data ke JSON

## Struktur dan Alur Data
- `main.py` menampilkan menu, menerima input, dan memanggil fungsi.
- `logika.py` memproses pencarian, CRUD, validasi status, dan rekap.
- `db_manager.py` membaca dan menyimpan `data.json`.
- Alur: input user -> `main.py` -> `logika.py` -> `db_manager.py` -> `data.json`.

## Cara Menjalankan
```powershell
python main.py
```

## Tabel Uji
| Skenario | Langkah | Hasil yang Diharapkan |
|---|---|---|
| Input menu huruf | Pilih menu dengan huruf | Pesan pilihan tidak valid |
| Input ID huruf | Masukkan `abc` saat ubah/hapus | Pesan ID harus berupa angka |
| ID tidak ditemukan | Masukkan ID yang tidak ada | Pesan ID tidak ditemukan |
| JSON hilang | Hapus `data.json`, jalankan ulang | Program menggunakan data kosong |
| JSON rusak | Isi `data.json` tidak valid | Pesan JSON rusak dan data kosong |
| Tambah laporan | Isi semua data lalu simpan | Data bertambah dan tersimpan |

## Keputusan Desain
1. Proyek dipisah menjadi tiga file agar menu, proses data, dan penyimpanan memiliki tanggung jawab masing-masing.
2. Status dinormalisasi menjadi Antri, Proses, atau Selesai agar rekap tetap konsisten.
3. Fungsi CRUD dibuat mengembalikan data agar proses antar file mudah dilacak.

## Link Video Presentasi
[OBS Studionya nggak bisa ngrekam suara pak]

