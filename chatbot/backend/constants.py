# backend/constants.py
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


TRANSCRIPTS_FOLDER = BASE_DIR / "data" / "transcripts"


VECTOR_DATABASE_PATH = BASE_DIR / "data" / "lancedb"


LANCEDB_TABLE_NAME = "transcript_chunks"

TRANSCRIPT_CHUNKS_PARQUET = BASE_DIR / "data" / "transcript_chunks.parquet"

