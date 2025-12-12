import asyncio
import azure.functions as func
from fastapi import FastAPI
from azure.functions import AsgiMiddleware

# --- FastAPI app ---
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
        # Lazy import تا cold start کمتر اذیت کند و اگر env ناقص بود کل اپ بالا بیاید
        from backend.rag import chat_once

        # chat_once sync است؛ در thread اجراش می‌کنیم
        rag_resp = await asyncio.to_thread(chat_once, question)

        # RagResponse طبق تستت این فیلدها را دارد
        return {
            "answer": rag_resp.answer,
            "filename": getattr(rag_resp, "filename", None),
            "filepath": getattr(rag_resp, "filepath", None),
        }

    except Exception as e:
        return {"error": str(e)}

# --- Azure Functions app ---
app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.function_name(name="fastapi_proxy")
@app.route(
    route="{*path}",         
    methods=["GET", "POST"],
    auth_level=func.AuthLevel.FUNCTION,
)
async def main(req: func.HttpRequest, context: func.Context):
    return await AsgiMiddleware(fastapi_app).handle_async(req, context)
