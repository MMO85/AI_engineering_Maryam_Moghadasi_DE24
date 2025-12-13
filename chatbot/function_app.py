import asyncio
import azure.functions as func
from fastapi import FastAPI
from azure.functions import AsgiMiddleware

fastapi_app = FastAPI()

@fastapi_app.get("/health")
def health():
    return {"status": "ok", "message": "proxy is alive"}

@fastapi_app.post("/ask")
async def ask(payload: dict):
    question = payload.get("question") or payload.get("query") or ""
    if not question:
        return {"error": "Missing 'question' in JSON body"}

    try:
      
        from backend.rag import chat_once
        rag_resp = await asyncio.to_thread(chat_once, question)

        return {
            "answer": rag_resp.answer,
            "filename": getattr(rag_resp, "filename", None),
            "filepath": getattr(rag_resp, "filepath", None),
        }
    except Exception as e:
        return {"error": f"RAG error: {e}"}

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.function_name(name="fastapi_proxy")
@app.route(route="{*path}", methods=["GET", "POST"], auth_level=func.AuthLevel.FUNCTION)
async def main(req: func.HttpRequest, context: func.Context):
    return await AsgiMiddleware(fastapi_app).handle_async(req, context)
