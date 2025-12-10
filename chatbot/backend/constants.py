from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parents[1]

# الان خود پوشه data محل فایل‌های transcript است
DATA_DIR = BASE_DIR / "data"
TRANSCRIPTS_DIR = DATA_DIR          # 👈 همین‌جا md ها هستن

KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"
LANCEDB_DIR = KNOWLEDGE_BASE_DIR / "lancedb"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
LANCEDB_TABLE_NAME = "transcript_chunks"

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "models/gemini-3-pro-preview")
