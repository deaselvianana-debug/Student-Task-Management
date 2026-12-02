# Skenario Pengujian API

Gunakan browser untuk GET, atau aplikasi seperti Postman/Thunder Client untuk POST, PATCH, dan DELETE.

| No | Skenario | Endpoint | Hasil yang diharapkan |
|---|---|---|---|
| 1 | Melihat daftar tugas | GET `/api/tasks` | HTTP 200, JSON daftar tugas |
| 2 | Menambah tugas valid | POST `/api/tasks` | HTTP 201, tugas tersimpan |
| 3 | Judul kosong | POST `/api/tasks` | HTTP 400, pesan validasi |
| 4 | Format tanggal salah | POST `/api/tasks` | HTTP 400, pesan format tanggal |
| 5 | Mengubah status | PATCH `/api/tasks/1` | HTTP 200, data berubah |
| 6 | ID tidak ditemukan | PATCH `/api/tasks/99999` | HTTP 404 |
| 7 | Menghapus tugas | DELETE `/api/tasks/1` | HTTP 200 |
| 8 | Endpoint tidak tersedia | GET `/api/tidak-ada` | HTTP 404 JSON |
| 9 | Statistik dashboard | GET `/api/stats` | HTTP 200, jumlah per status |
