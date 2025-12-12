
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path

import lancedb
import pandas as pd

from backend.data_models import Article
from backend.constants import (
    VECTOR_DATABASE_PATH,
    LANCEDB_TABLE_NAME,
    TRANSCRIPTS_FOLDER,
    TRANSCRIPT_CHUNKS_PARQUET,
)




def load_from_parquet() -> list[dict]:
    """
    پارکت transcript_chunks را می‌خواند و هر ردیف را به دیکشنری
    با کلیدهای مورد انتظار مدل Article تبدیل می‌کند:
    doc_id, filepath, filename, content
    """
    df = pd.read_parquet(TRANSCRIPT_CHUNKS_PARQUET)

    # اگر chunk_text نبود ولی text بود، تغییر نام بده
    if "chunk_text" not in df.columns and "text" in df.columns:
        df = df.rename(columns={"text": "chunk_text"})

    required_cols = {"id", "chunk_text"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns in parquet file: {missing}. "
            f"Available columns: {list(df.columns)}"
        )

    articles: list[dict] = []
    for _, row in df.iterrows():
        articles.append(
            {
                # این می‌شود doc_id در مدل Article
                "doc_id": str(row["id"]),
                # مسیر فایل اصلی (اگر source_file داشتیم)
                "filepath": str(row.get("source_file", "")),
                # اسم فایل / ویدیو
                "filename": str(row.get("video_id") or row["id"]),
                # خود متن چانک
                "content": str(row["chunk_text"]),
            }
        )

    print(f"Loaded {len(articles)} chunks from {TRANSCRIPT_CHUNKS_PARQUET}")
    return articles


def load_from_transcripts_folder() -> list[dict]:
    """
    اگر پارکت نبود / خراب بود، از فایل‌های خام در فولدر transcripts می‌خوانیم.
    اینجا هم خروجی دیکشنری‌هایی با همان کلیدهای Article است.
    """
    transcripts_dir = Path(TRANSCRIPTS_FOLDER)

    if not transcripts_dir.exists():
        print(f"Transcript folder not found: {transcripts_dir.resolve()}")
        return []

    articles: list[dict] = []

    for path in transcripts_dir.glob("*.txt"):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="latin-1")

        articles.append(
            {
                "doc_id": path.stem,
                "filepath": str(path.resolve()),
                "filename": path.stem,
                "content": text,
            }
        )

    print(f"Loaded {len(articles)} raw articles from {transcripts_dir}")
    return articles


def main():
    # مطمئن شو فولدر دیتابیس وجود دارد
    VECTOR_DATABASE_PATH.mkdir(parents=True, exist_ok=True)

    # 1) اول تلاش می‌کنیم از parquet بخوانیم
    try:
        articles = load_from_parquet()
    except FileNotFoundError:
        print(f"Parquet file not found at {TRANSCRIPT_CHUNKS_PARQUET}, falling back to raw transcripts…")
        articles = []
    except ValueError as e:
        print(f"Error loading parquet: {e}. Falling back to raw transcripts…")
        articles = []

    # 2) اگر پارکت نداشتیم یا خالی بود، می‌رویم سراغ فولدر transcripts
    if not articles:
        articles = load_from_transcripts_folder()

    if not articles:
        print("❌ No transcripts found – nothing to ingest.")
        return

    db = lancedb.connect(str(VECTOR_DATABASE_PATH))

    if LANCEDB_TABLE_NAME in db.table_names():
        table = db.open_table(LANCEDB_TABLE_NAME)
        table.add(articles)
        print(f"✅ Added {len(articles)} rows to existing table '{LANCEDB_TABLE_NAME}'")
    else:
        table = db.create_table(LANCEDB_TABLE_NAME, schema=Article)
        table.add(articles)
        print(f"✅ Created table '{LANCEDB_TABLE_NAME}' with {len(articles)} rows")


if __name__ == "__main__":
    main()
