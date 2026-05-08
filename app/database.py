import sqlite3
import os
from datetime import datetime

DB_PATH = "portfolio.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize database with required tables."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL,
            is_read INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            tags TEXT NOT NULL,
            github_url TEXT,
            demo_url TEXT,
            status TEXT DEFAULT 'active',
            created_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS research (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            authors TEXT NOT NULL,
            venue TEXT NOT NULL,
            year INTEGER NOT NULL,
            abstract TEXT,
            paper_url TEXT,
            tags TEXT,
            citations INTEGER DEFAULT 0
        )
    """)

    # Seed projects if empty
    cursor.execute("SELECT COUNT(*) FROM projects")
    if cursor.fetchone()[0] == 0:
        _seed_projects(cursor)

    # Seed research if empty
    cursor.execute("SELECT COUNT(*) FROM research")
    if cursor.fetchone()[0] == 0:
        _seed_research(cursor)

    conn.commit()
    conn.close()


def _seed_projects(cursor):
    now = datetime.now().isoformat()
    projects = [
        (
            "Cyber-Organic Neural Interface",
            "Sistem antarmuka neural berbasis deep learning yang menggabungkan sinyal biologis dengan komputasi quantum untuk analisis real-time.",
            "PyTorch,FastAPI,CUDA,WebSocket",
            "https://github.com/hikmal/neural-interface",
            "https://demo.hikmal.dev/neural",
            "active",
            now,
        ),
        (
            "Autonomous Vision System",
            "Pipeline computer vision end-to-end untuk deteksi objek multi-skala menggunakan arsitektur transformer yang dioptimasi untuk edge computing.",
            "YOLOv8,TensorRT,OpenCV,Docker",
            "https://github.com/hikmal/vision-system",
            None,
            "active",
            now,
        ),
        (
            "LLM Fine-Tuning Framework",
            "Framework modular untuk fine-tuning large language models dengan teknik LoRA dan QLoRA yang efisien dalam penggunaan memori GPU.",
            "Transformers,LoRA,PEFT,Wandb",
            "https://github.com/hikmal/llm-framework",
            "https://demo.hikmal.dev/llm",
            "active",
            now,
        ),
        (
            "Reinforcement Learning Trading Bot",
            "Agent RL yang dilatih dengan PPO dan SAC untuk strategi trading algoritmik pada pasar kripto dengan manajemen risiko adaptif.",
            "RLlib,Gymnasium,Pandas,Plotly",
            "https://github.com/hikmal/rl-trading",
            None,
            "research",
            now,
        ),
        (
            "Multi-Modal Sentiment Engine",
            "Model analisis sentimen multi-modal yang memproses teks, audio, dan ekspresi wajah secara simultan dengan fusion layer adaptif.",
            "BERT,Wav2Vec2,OpenFace,Flask",
            "https://github.com/hikmal/sentiment-engine",
            "https://demo.hikmal.dev/sentiment",
            "active",
            now,
        ),
        (
            "Distributed ML Pipeline",
            "Infrastruktur pipeline machine learning terdistribusi dengan Apache Kafka untuk streaming data dan Kubernetes untuk orkestrasi model serving.",
            "Kafka,Kubernetes,MLflow,Ray",
            "https://github.com/hikmal/ml-pipeline",
            None,
            "active",
            now,
        ),
    ]
    cursor.executemany(
        "INSERT INTO projects (title, description, tags, github_url, demo_url, status, created_at) VALUES (?,?,?,?,?,?,?)",
        projects,
    )


def _seed_research(cursor):
    research = [
        (
            "Adaptive Neural Architecture Search with Organic Topology Constraints",
            "Hikmal Herdiansyah, Dr. Siti Rahayu, Prof. Ahmad Fauzi",
            "NeurIPS 2024",
            2024,
            "Kami mengusulkan metode NAS baru yang mengintegrasikan kendala topologi organik terinspirasi dari struktur jaringan biologis, mencapai peningkatan 23% dalam efisiensi parameter dibanding baseline state-of-the-art.",
            "https://arxiv.org/abs/2024.xxxxx",
            "Neural Architecture Search,Organic Computing,Deep Learning",
            47,
        ),
        (
            "Quantum-Classical Hybrid Inference for Edge AI Systems",
            "Hikmal Herdiansyah, Rizky Pratama",
            "ICML 2024",
            2024,
            "Framework inferensi hibrid yang memanfaatkan komputasi quantum untuk lapisan attention dalam transformer, mengurangi kompleksitas komputasi dari O(n²) menjadi O(n log n) pada hardware edge.",
            "https://arxiv.org/abs/2024.yyyyy",
            "Quantum Computing,Edge AI,Transformers",
            31,
        ),
        (
            "Synaptic Plasticity-Inspired Continual Learning Without Catastrophic Forgetting",
            "Hikmal Herdiansyah, Dr. Maya Kusuma, Dian Pertiwi",
            "ICLR 2023",
            2023,
            "Mekanisme pembelajaran kontinu baru terinspirasi dari plasticitas sinaptik biologis yang secara efektif mencegah forgetting katastropis sambil mempertahankan aksesibilitas pengetahuan lama.",
            "https://arxiv.org/abs/2023.zzzzz",
            "Continual Learning,Neuroplasticity,Memory",
            89,
        ),
        (
            "Cross-Lingual Transfer for Low-Resource Indonesian NLP",
            "Hikmal Herdiansyah, Nurul Hidayah",
            "ACL 2023",
            2023,
            "Investigasi teknik transfer lintas bahasa untuk meningkatkan performa NLP pada bahasa Indonesia dan bahasa daerah Nusantara dengan dataset terbatas menggunakan pendekatan meta-learning.",
            "https://arxiv.org/abs/2023.aaaaa",
            "NLP,Transfer Learning,Indonesian Language",
            62,
        ),
    ]
    cursor.executemany(
        "INSERT INTO research (title, authors, venue, year, abstract, paper_url, tags, citations) VALUES (?,?,?,?,?,?,?,?)",
        research,
    )


# CRUD Operations
def save_message(name: str, email: str, subject: str, message: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO messages (name, email, subject, message, created_at) VALUES (?,?,?,?,?)",
        (name, email, subject, message, datetime.now().isoformat()),
    )
    conn.commit()
    msg_id = cursor.lastrowid
    conn.close()
    return msg_id


def get_all_projects():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projects ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_all_research():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM research ORDER BY year DESC, citations DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_messages():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM messages ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]
