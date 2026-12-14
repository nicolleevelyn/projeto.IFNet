import os
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Banco em uso: "sqlite" (local), "postgresql" (Supabase) ou "mysql"
CURRENT_DATABASE = os.getenv("CURRENT_DATABASE", "sqlite").lower()

SQLITE_DATABASE_PATH = BASE_DIR / "instance" / "ifnet.db"

DB_USERNAME = os.getenv("DB_USERNAME", "")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "")
DB_PORT = os.getenv("DB_PORT", "")
DB_NAME = os.getenv("DB_NAME", "postgres")

if CURRENT_DATABASE == "sqlite":
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{SQLITE_DATABASE_PATH}"
elif CURRENT_DATABASE == "mysql":
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+mysqlconnector://{DB_USERNAME}:{quote_plus(DB_PASSWORD)}"
        f"@{DB_HOST}:{DB_PORT or 3306}/{DB_NAME}"
    )
elif CURRENT_DATABASE == "postgresql":
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql+psycopg2://{DB_USERNAME}:{quote_plus(DB_PASSWORD)}"
        f"@{DB_HOST}:{DB_PORT or 5432}/{DB_NAME}"
    )
else:
    raise RuntimeError(
        f"CURRENT_DATABASE inválido: {CURRENT_DATABASE!r}. "
        "Use 'sqlite', 'postgresql' ou 'mysql'."
    )


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "chave-de-desenvolvimento-troque-antes-de-publicar")
    SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Evita erros com conexões que o pooler do Supabase fecha por inatividade
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 300}