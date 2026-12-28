# Website SMP Muhammadiyah 2 Masaran

Tugas 2 mata kuliah Pemrograman Web berbasis Framework (TIF1336). Bukan website resmi SMP Muhammadiyah 2 Masaran.

## Anggota
| Nama | NIM | Kontribusi |
|---|---|---|
| Hanif | L200240048 | Backend, frontend, Docker |
| NAMA TEMAN | NIM TEMAN | ISI KONTRIBUSI |

## Teknologi
- Backend: Django, Django REST Framework, JWT (simplejwt), drf-spectacular
- Frontend: Vite + React, React Router
- Database: SQLite (pengembangan), PostgreSQL (Docker dan produksi)

## Arsitektur
```mermaid
flowchart LR
    B["Browser (Pengguna / Pengurus)"] --> FE["Frontend (Vite + React)"]
    FE -->|"REST API (HTTPS / JSON + JWT)"| BE["Backend API (Django + DRF)"]
    BE --> DB[("Database (PostgreSQL)")]
    BE --> OS[("Object Storage (Supabase Storage)")]
```

## Menjalankan di laptop
Salin `.env.example` menjadi `.env` di folder `backend` dan `frontend`.

Backend:

    cd backend
    uv sync
    uv run python manage.py migrate
    uv run python manage.py seed_data
    uv run python manage.py createsuperuser
    uv run python manage.py runserver

Frontend (terminal lain):

    cd frontend
    npm install
    npm run dev

Website: http://localhost:3000, dokumentasi API: http://localhost:8000/api/docs/

## Menjalankan dengan Docker

    docker compose up --build
    docker compose exec api uv run python manage.py seed_data
    docker compose exec api uv run python manage.py createsuperuser

## Test

    cd backend
    uv run python manage.py test

## Deployment dan URL produksi
| Komponen | URL | Platform | Alasan |
|---|---|---|---|
| Frontend | `belum di-deploy` | Vercel / Render / Railway | Mudah untuk Vite + React dan mendukung domain kustom HTTPS |
| Backend API | `belum di-deploy` | Render / Railway | Mendukung Dockerfile backend Django + Gunicorn |
| Swagger Docs | `belum di-deploy` (`/api/docs/`) | Sama dengan Backend | Dokumentasi otomatis dari `drf-spectacular` |
| Database | - | Supabase / Neon (PostgreSQL) | PostgreSQL terkelola dengan tier gratis |
| Object Storage | - | Supabase Storage (S3) | Menyimpan gambar unggahan secara permanen saat redeploy |

## Penyimpanan token
Token JWT disimpan di `sessionStorage`, sehingga hilang saat tab ditutup. Risikonya, token bisa dicuri jika ada celah XSS. Saat access token kedaluwarsa, frontend memintanya lagi memakai refresh token. Jika refresh gagal, pengguna diarahkan ke `/masuk`.

## Sumber data
| Data | Sumber | Tanggal diambil |
|---|---|---|
| Visi dan Misi | https://smpmuh2masaran.sch.id/read/3/visi-dan-misi | 28 Desember 2026 |
| Profil, sejarah, alamat, telepon, email, kepala sekolah | https://smpmuh2masaran.sch.id | 28 Desember 2026 |
| Jumlah siswa (355), guru (24), rombel (13) | https://kemendikdasmen.go.id (NPSN 20312887) | 28 Desember 2026 |
| Program dan berita kegiatan | https://smpmuh2masaran.sch.id | 28 Desember 2026 |
| Foto/gambar & daftar pengurus lengkap | belum tersedia | - |

## Atribusi
Logo Muhammadiyah: K. H. Siradj Dahlan, vektor oleh Hibensis, via Wikimedia Commons, lisensi CC BY-SA 4.0.