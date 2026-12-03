# Link github : https://github.com/deaselvianana-debug/Student-Task-Management.git
# Link vidio : https://drive.google.com/file/d/1fHn_TmlVoEdfVN-F5jv7iriTEiYcDf6E/view?usp=drivesdk

# Student Task Management

Aplikasi web sederhana untuk mencatat dan mengelola tugas mahasiswa. Dibangun menggunakan Python, Flask, SQLite, REST API (JSON), HTML, CSS, dan JavaScript.

## Fitur
- Dashboard total tugas, belum dikerjakan, sedang dikerjakan, dan selesai.
- Tambah, lihat, cari, filter, edit, dan hapus tugas.
- Database SQLite agar data tetap tersimpan.
- REST API dengan format JSON.
- Validasi input dan pesan kesalahan dengan HTTP status code.
- Dockerfile dan Docker Compose.

## Menjalankan di Windows (tanpa Docker)
1. Pastikan Python sudah terpasang.
2. Buka folder proyek di VS Code.
3. Buka Terminal: **Terminal > New Terminal**.
4. (Opsional) Buat virtual environment:
   ```bash
   python -m venv .venv
   ```
5. Aktifkan:
   ```powershell
   .venv\\Scripts\\Activate.ps1
   ```
   Jika PowerShell menolak aktivasi, jalankan `python -m pip install -r requirements.txt` tanpa aktivasi.
6. Instal Flask:
   ```bash
   python -m pip install -r requirements.txt
   ```
7. Jalankan:
   ```bash
   python app.py
   ```
8. Buka browser: http://127.0.0.1:5000

## Menjalankan dengan Docker
Build image:
```bash
docker build -t student-task-management .
```
Jalankan container:
```bash
docker run -d --name student-task-management -p 5000:5000 student-task-management
```
Buka http://localhost:5000

Atau gunakan Docker Compose:
```bash
docker compose up --build
```
Catatan: untuk penyimpanan persisten dengan Docker Compose, sesuaikan lokasi database ke volume bila diperlukan.

## REST API
Semua respons API menggunakan JSON.

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/tasks` | Melihat semua tugas |
| GET | `/api/tasks?q=laporan` | Mencari tugas |
| GET | `/api/tasks?status=Selesai` | Filter status |
| POST | `/api/tasks` | Menambah tugas |
| PATCH | `/api/tasks/1` | Mengubah tugas |
| DELETE | `/api/tasks/1` | Menghapus tugas |
| GET | `/api/stats` | Statistik dashboard |

Contoh body POST:
```json
{
  "title": "Membuat Laporan Kuliah",
  "description": "Menyelesaikan laporan tugas mata kuliah Sistem Informasi.",
  "due_date": "2026-12-05"
}
```

Contoh uji error: kirim POST `/api/tasks` dengan JSON `{ "title": "" }`. API mengembalikan HTTP 400 dan pesan bahwa judul wajib diisi. ID yang tidak ditemukan menghasilkan HTTP 404.

## Penerapan materi pemrograman
- Variabel dan tipe data: atribut tugas, ID, tanggal, status, dan hasil query.
- Operator/perbandingan/logika: validasi dan filter status/kata kunci.
- Percabangan: validasi input dan pemilihan status.
- Perulangan: membentuk daftar tugas dari hasil database.
- Function: `get_connection`, `init_db`, `load_tasks`, dan endpoint API.
- Struktur data: list hasil tugas, dictionary data JSON, tuple parameter SQL.
- Inheritance: `Task` mewarisi `BaseTask`.
- Encapsulation: atribut privat `__status`, diakses melalui `get_status()` dan `set_status()`.

## Rencana minimal 5 commit GitHub
Lakukan bertahap (jangan satu commit saja), misalnya:
1. `git add models.py database.py && git commit -m "Add task model and SQLite database"`
2. `git add app.py requirements.txt && git commit -m "Create Flask app and REST API"`
3. `git add templates static && git commit -m "Build task management dashboard"`
4. `git add Dockerfile docker-compose.yml .dockerignore && git commit -m "Add Docker configuration"`
5. `git add README.md .gitignore && git commit -m "Document project and setup"`

Sebelum push, buat repository **Public** di GitHub lalu hubungkan sesuai instruksi GitHub:
```bash
git init
git branch -M main
git remote add origin URL_REPOSITORY_GITHUB_KAMU
git push -u origin main
```
Untuk memenuhi ketentuan lima commit, lakukan commit bernomor 1–5 secara berurutan. Jangan mengaku Docker berhasil sebelum benar-benar menjalankan `docker build` dan `docker run`.

## Struktur folder
```text
student-task-management/
├── app.py
├── main.py
├── models.py
├── database.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── app.js
    └── style.css
```
