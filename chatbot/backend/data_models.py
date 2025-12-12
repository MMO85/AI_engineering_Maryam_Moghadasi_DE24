from pydantic import BaseModel, Field
from lancedb.embeddings import get_registry
from lancedb.pydantic import LanceModel, Vector

# ---------- تنظیم مدل امبدینگ Gemini ----------
# این همون چیزیه که تو قبلاً نوشتی
embedding_model = get_registry().get("gemini-text").create(
    name="gemini-embedding-001"
)

EMBEDDING_DIM = 3072


class Article(LanceModel):
    doc_id: str
    filepath: str
    filename: str = Field(description="the stem of the file i.e. without the suffix")

    # متن که از روی آن امبدینگ ساخته می‌شود
    content: str = embedding_model.SourceField()

    # خود امبدینگ، به صورت خودکار توسط LanceDB ساخته می‌شود
    embedding: Vector(EMBEDDING_DIM) = embedding_model.VectorField()


class Prompt(BaseModel):
    prompt: str = Field(
        description="prompt from user, if empty consider prompt as missing"
    )


class RagResponse(BaseModel):
    filename: str = Field(description="filename of the retrieved file without suffix")
    filepath: str = Field(description="absolute path to the retrieved file")
    answer: str = Field(description="answer based on the retrieved file")
