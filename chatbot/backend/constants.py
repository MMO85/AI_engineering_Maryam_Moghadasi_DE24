# backend/constants.py
from pathlib import Path

# ریشه پروژه (chatbot/)
BASE_DIR = Path(__file__).resolve().parent.parent


TRANSCRIPTS_FOLDER = BASE_DIR / "data" / "transcripts"

# مسیر دیتابیس لنس‌دی‌بی
VECTOR_DATABASE_PATH = BASE_DIR / "data" / "lancedb"

# نام جدول لنس‌دی‌بی
LANCEDB_TABLE_NAME = "transcript_chunks"

TRANSCRIPT_CHUNKS_PARQUET = BASE_DIR / "data" / "transcript_chunks.parquet"

