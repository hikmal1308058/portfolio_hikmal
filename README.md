# Hikmal Herdiansyah — AI Engineer Portfolio (Fullstack Python)

## Tech Stack
- **Backend:** FastAPI (Python)
- **Templating:** Jinja2
- **Database:** SQLite (file-based, zero config)
- **Frontend:** Tailwind CSS CDN + Material Symbols
- **Design System:** Cyber-Organic (glassmorphism, purple/teal palette)

## Struktur Proyek

```
portfolio_fullstack/
├── main.py                  # FastAPI entry point
├── requirements.txt
├── portfolio.db             # SQLite (auto-created)
├── app/
│   ├── database.py          # DB init, CRUD, seed data
│   ├── models.py            # Pydantic schemas
│   └── routers/
│       ├── pages.py         # HTML page routes
│       └── api.py           # REST API routes
├── templates/
│   ├── base.html            # Base layout + nav + footer
│   ├── home.html            # Beranda (hero, projects, skills)
│   ├── research.html        # Halaman riset & publikasi
│   ├── skills.html          # Halaman keahlian teknis
│   └── contact.html         # Halaman kontak + form
└── static/
    ├── css/
    ├── js/
    └── images/
```

## Cara Menjalankan

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Jalankan server
python main.py
# atau
uvicorn main:app --reload --port 8000

# 3. Buka browser
# http://localhost:8000
```

## API Endpoints

| Method | Path | Deskripsi |
|--------|------|-----------|
| GET | `/` | Halaman beranda |
| GET | `/research` | Halaman riset |
| GET | `/skills` | Halaman keahlian |
| GET | `/contact` | Halaman kontak |
| POST | `/api/contact` | Submit form kontak (JSON) |
| GET | `/api/projects` | Data proyek (JSON) |
| GET | `/api/research` | Data riset (JSON) |
| GET | `/api/health` | Health check |
| GET | `/docs` | Swagger UI (auto-generated) |

## Database

SQLite database (`portfolio.db`) dibuat otomatis saat pertama kali dijalankan dengan data seed:
- 6 proyek portfolio
- 4 paper riset
- Tabel messages untuk form kontak

## Kustomisasi

Edit data di `app/database.py` pada fungsi `_seed_projects()` dan `_seed_research()` untuk menyesuaikan konten dengan data Anda sendiri.
