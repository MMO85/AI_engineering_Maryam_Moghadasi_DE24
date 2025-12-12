# frontend/app.py
import os
import requests
import streamlit as st

st.set_page_config(page_title="YouTuber RAG Chatbot")

st.title("YouTuber RAG Chatbot 🎓")

# ---- config from env ----
BASE_URL = os.getenv("FUNCTION_APP_BASE_URL", "").strip()
API_CODE = os.getenv("FUNCTION_APP_API", "").strip()

if not BASE_URL:
    st.error("API request failed: FUNCTION_APP_BASE_URL is not set. مثال: https://<app>.azurewebsites.net")
    st.stop()

# اگر کاربر فقط دامنه داد
if not BASE_URL.startswith("http"):
    BASE_URL = "https://" + BASE_URL

# تمیزکاری ورودی: اگر کاربر اشتباهی /api یا /fastapi_proxy یا /ask داده بود حذف کن
BASE_URL = BASE_URL.rstrip("/")
for suffix in ("/api", "/fastapi_proxy", "/ask"):
    if BASE_URL.endswith(suffix):
        BASE_URL = BASE_URL[: -len(suffix)].rstrip("/")

# چون در host.json داری routePrefix:""  => هیچ /api نداریم
# و در FastAPI endpoint واقعی /ask است
API_URL = f"{BASE_URL}/ask"

params = {}
if API_CODE:
    params["code"] = API_CODE  # برای AuthLevel.FUNCTION لازمه

# --- init chat history ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- render history ---
for msg in st.session_state.messages:
    with st.chat_message("user" if msg["role"] == "user" else "assistant"):
        st.markdown(msg["content"])

# --- new input ---
question = st.chat_input("Ask the YouTuber a question about the videos:")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                resp = requests.post(
                    API_URL,
                    params=params,
                    json={"question": question},
                    timeout=60,
                )

                if resp.status_code == 401:
                    st.error("HTTP 401 (Unauthorized). FUNCTION_APP_API (code) را درست ست کن.")
                    st.stop()

                resp.raise_for_status()
                data = resp.json()

                answer_text = data.get("answer", "")
                if not answer_text:
                    answer_text = f"Unexpected response: {data}"

                # برای وقتی RAG اضافه شد
                filename = data.get("filename")
                filepath = data.get("filepath")

                source_info = ""
                if filename or filepath:
                    source_info = "\n\n---\n"
                    if filename:
                        source_info += f"**Source file:** {filename}\n\n"
                    if filepath:
                        source_info += f"`{filepath}`"

                full_answer = answer_text + source_info
                st.markdown(full_answer)

                st.session_state.messages.append({"role": "assistant", "content": full_answer})

            except requests.exceptions.HTTPError as e:
                st.error(f"API request failed: {e}\n\nURL: {resp.url}\n\nBody: {resp.text[:500]}")
                st.session_state.messages.append({"role": "assistant", "content": f"API request failed: {e}"})
            except Exception as e:
                st.error(f"Error calling API: {e}")
                st.session_state.messages.append({"role": "assistant", "content": f"Error calling API: {e}"})
