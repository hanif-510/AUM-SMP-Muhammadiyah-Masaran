# Website SMP Muhammadiyah 2 Masaran

Tugas 2 mata kuliah Pemrograman Web berbasis Framework (TIF1336). Bukan website resmi SMP Muhammadiyah 2 Masaran.

## Anggota
| Nama | NIM | Kontribusi |
|---|---|---|
| Hanif | L200240048 | Backend, frontend, Deploy, api |
| Fatkhul | L200240049 | Frontend, docker, readme |

## Teknologi
- Backend: Django, Django REST Framework, JWT (simplejwt), drf-spectacular
- Frontend: Vite + React, React Router
- Database: SQLite (pengembangan), PostgreSQL (Docker dan produksii)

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
| Frontend | https://smpmuh2masaran.haniffatkul.my.id | Vercel | Gratis tanpa kartu, dukungan bawaan Vite + React & HTTPS |
| Backend API | https://smpmuh2masaran-api.vercel.app | Vercel | Gratis tanpa kartu, serverless Python (`@vercel/python`) |
| Swagger Docs | https://smpmuh2masaran-api.vercel.app/api/docs/ | Vercel | Dokumentasi otomatis dari `drf-spectacular` |
| Database | - | Supabase (PostgreSQL) | PostgreSQL terkelola dengan tier gratis |
| Object Storage | - | Supabase Storage (S3) | Menyimpan gambar unggahan secara permanen saat redeploy |

## Domain dan DNS
- **Registrar**: DomaiNesia
- **Domain**: `haniffatkul.my.id`

| Type | Name / Host | Value / Target | Keterangan |
|---|---|---|---|
| `CNAME` | `smpmuh2masaran` | `37126c68be6cf0ae.vercel-dns-017.com` | Frontend (Vercel) |

## Environment Variable
Daftar lengkap nama variabel tanpa nilai rahasia ada di [backend/.env.example](backend/.env.example) dan [frontend/.env.example](frontend/.env.example):
- **Backend**: `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `CORS_ALLOWED_ORIGINS`, `DATABASE_URL`, `S3_BUCKET`, `S3_ENDPOINT_URL`, `S3_REGION`, `S3_ACCESS_KEY`, `S3_SECRET_KEY`.
- **Frontend**: `VITE_API_URL`.

## Penyimpanan token
Token JWT disimpan di `sessionStorage`, sehingga hilang saat tab ditutup. Risikonya, token bisa dicuri jika ada celah XSS. Saat access token kedaluwarsa, frontend memintanya lagi memakai refresh token. Jika refresh gagal, pengguna diarahkan ke `/masuk`.

## Sumber data
| Data | Sumber | Tanggal diambil |
|---|---|---|
| Visi dan Misi | https://smpmuh2masaran.sch.id/read/3/visi-dan-misi | 28 Desember 2026 |
| Profil, sejarah, alamat, telepon, email, kepala sekolah | https://smpmuh2masaran.sch.id | 28 
Desember 2026 |
| Jumlah siswa (355), guru (24), rombel (13) | https://kemendikdasmen.go.id (NPSN 20312887) | 28 Desember 2026 |
| Profil, sejarah, alamat, telepon, email, kepala sekolah | https://smpmuh2masaran.sch.id | 28 Desember 2026 |
| Data dan foto guru | https://smpmuh2masaran.sch.id/direktori-guru-dan-tenaga-kependidikan | 28 Desember 2026 |

## Atribusi
Logo Muhammadiyah: K. H. Siradj Dahlan, vektor oleh Hibensis, via Wikimedia Commons, lisensi CC BY-SA 4.0.

## Objekk
| Keterangan | Isi |
|---|---|
| Nama | SMP Muhammadiyah 2 Masaran |
| Jenis | AUM pendidikan |
| Wilayah | Masaran, Kabupaten Sragen, Jawa Tengah |
| Organisasi induk | Majelis Dikdasmen PDM Kabupaten Sragen |

## Kode dari Tugas 1
Tidak ada.
