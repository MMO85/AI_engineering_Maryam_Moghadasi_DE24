# YouTuber RAG Chatbot 🎓
This project was built to answer questions about YouTube lecture content in a reliable way.
Instead of letting a language model guess answers, the system first searches the actual video transcripts and then generates a response based on that content.

The user interacts with a simple Streamlit chat interface, which sends the question to a serverless backend API built with FastAPI and deployed on Azure Functions. The backend coordinates the request and passes it to the core RAG logic. Relevant transcript chunks are retrieved from a vector database (LanceDB), and the language model generates an answer guided by this retrieved information.

Finally, the answer is returned to the frontend and displayed to the user.
This approach ensures that answers are grounded in real data and demonstrates a clear end-to-end RAG pipeline.

------------------------------------------------------------------------

##  Key Concepts Demonstrated

-   Retrieval-Augmented Generation (RAG)\
-   Vector similarity search with embeddings\
-   Serverless ML deployment using Azure Functions\
-   Separation of frontend, backend, and data layers\
-   Practical use of LLM agents in real systems

------------------------------------------------------------------------

##  System Architecture Overview

    User
     │
     │  (chat messages)
     ▼
    Streamlit Frontend
     │
     │  HTTP POST /ask
     ▼
    Azure Functions (FastAPI + ASGI)
     │
     │  calls
     ▼
    PydanticAI Agent
     │
     │  retrieves context
     ▼
    LanceDB (Transcript Chunks)

------------------------------------------------------------------------
## 🔗 How Things Are Connected

The system is divided into three main layers, each with a clear responsibility.

### Frontend (Streamlit)
- Collects user questions via a chat interface
- Sends HTTP requests to the backend API
- Displays answers returned from the backend

### Backend API (Azure Functions + FastAPI)
- Receives questions from the frontend
- Acts as a bridge between the UI and the RAG logic
- Runs in a serverless environment and scales on demand

### RAG Logic & Data Layer
- Retrieves relevant transcript chunks from LanceDB using vector similarity search
- Uses a language model to generate answers based only on retrieved content
- Returns structured and grounded responses to the API layer



##  How to Run the Project

### 1. Install dependencies

``` bash
pip install -r requirements.txt
```

### 2. Start the frontend

``` bash
streamlit run frontend/app.py
```

The application will be available at:

    http://localhost:8501
    Network URL: http://192.168.0.5:8501
    ![alt text](<Screenshot 2025-12-13 111650.png>)

------------------------------------------------------------------------

##  Backend API

### Health check

    GET /health
    https://maryam-rag-func-std-bcasaxdybngka6fp.swedencentral-01.azurewebsites.net/health?code=FUNCTION_KEY
    
### Ask a question

    POST /ask
    https://maryam-rag-func-std-bcasaxdybngka6fp.swedencentral-01.azurewebsites.net/ask?code=FUNCTION_KEY

Example request:

``` bash
curl -X POST \
"https://maryam-rag-func-std-bcasaxdybngka6fp.swedencentral-01.azurewebsites.net/ask?code=4Z1MZp6_..." \
-H "Content-Type: application/json" \
-d '{"question":"What is Python?"}'
```

------------------------------------------------------------------------
The project includes:
- Streamlit chat interface showing user questions and answers
- Azure Function deployed and accessible via HTTP endpoint
- Repository structure demonstrating separation of concerns


## ⭐ Interesting Highlights of the Lab

-   Integration of FastAPI inside Azure Functions using ASGI\

![alt text](<Screenshot 2025-12-13 120358.png>)
-   Use of vector databases for semantic retrieval\
-   LLM responses constrained by retrieved knowledge\

-   Serverless deployment suitable for scalable ML applications
![alt text](<Screenshot 2025-12-13 002355.png>)

