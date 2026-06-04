# 🧠 Hybrid GenAI Chatbot (SQL + Vector + LangGraph)

A production-style **hybrid AI chatbot system** that intelligently routes user queries between:

- 🐘 Structured SQL database (PostgreSQL)
- 🔎 Vector knowledge base (Pinecone)

Built using:
- LangGraph (orchestration)
- Mistral LLM (`mistral-small-2506`)
- Pinecone Vector DB
- PostgreSQL
- FastAPI backend

---

# 🚀 Key Features

## ✅ Strict Routing System (CRITICAL REQUIREMENT)
- SQL queries → ONLY SQL pipeline
- Semantic queries → ONLY Vector pipeline
- No cross-contamination between pipelines

## 🧠 Hybrid Router
- Rule-based classification (fast path)
- Mistral LLM fallback (edge cases)
- Ensures high routing accuracy

## 🐘 SQL Pipeline (Custom Implementation)
- LLM-generated SQL queries
- SQL validation layer (security)
- PostgreSQL execution engine
- Structured result formatting
- Supports:
  - Joins
  - Aggregations
  - Filters
  - Date-based queries

## 🔎 Vector Pipeline (Pinecone)
- PDF + JSON ingestion
- Chunking strategy (policy-aware)
- Sentence-transformer embeddings
- Metadata-aware retrieval
- Context-grounded response generation

## ⚙️ LangGraph Orchestration
- Fully modular agent workflow
- Conditional routing logic
- Clean separation of concerns

---

# 🏗️ System Architecture

                                        User Query
                                            ↓
                            Hybrid Router (Rules + Mistral)
                                            ↓
                    ┌──────────────────────┬──────────────────────┐

            SQL Pipeline                                       Vector Pipeline
                │                                                   │
        SQL Generator                                           Pinecone Retrieval
                │                                                    │
        SQL Validator                                           Context Builder
                │                                                    │
        SQL Executor                                            LLM Answer Generator

            └────────────────────────────────┬─────────────────────────────────┘
                                        
                                        Final Response


---

# 📂 Project Structure

```
app/
├── main.py                 # FastAPI entrypoint
├── config.py               # application configuration and DB settings
├── state.py                # shared workflow state model
├── Readme.md               # project documentation
├── requirements.txt        # Python dependencies
├── .env                    # local environment variables
├── graph/
│   └── workflow.py         # LangGraph workflow orchestration
├── nodes/
│   ├── router.py           # route queries to SQL or vector pipeline
│   ├── sql_generator.py    # generate SQL from natural language
│   ├── sql_executor.py     # validate and execute SQL queries
│   ├── vector_retriever.py # retrieve vector search results
│   ├── response.py         # build the final chatbot answer
├── services/
│   ├── llm.py              # LLM client wrapper
│   ├── db.py               # PostgreSQL helper and connection handling
│   ├── pinecone.py         # Pinecone vector store integration
│   ├── embeddings.py       # embeddings 
├── prompts/
│   ├── router_prompt.py    # prompt templates for routing logic
│   ├── sql_prompt.py       # prompt templates for SQL generation
├── utils/
│   ├── sql_validator.py    # SQL safety and validation rules
data/
├── documents/              # source documents for ingestion
├── sql/                    # SQL data files and schema definitions
└── scripts/
    ├── create_db.py
    ├── create_tables.py
    ├── generate_json_data.py
    ├── generate_pdf_docs.py
    ├── ingest.py
    ├── seed_sql_data.py
    └── ingestion/           # ingestion helpers and loaders
```

---

# ⚙️ Setup Instructions

## 1. Clone repository
```bash
git clone <repo_url>
cd project
```

## 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate    # Windows
```

## 3. Install dependencies
```bash
pip install -r requirements.txt
```

## 4. Configure environment variables
Create a `.env` file with the following values:

```env
MISTRAL_API_KEY=your_key
PINECONE_API_KEY=your_key
PINECONE_INDEX=your_index
DB_NAME=hybrid_bot
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

## 5. Create database tables
```bash
python scripts/create_tables.py
```

## 6. Seed SQL data
```bash
python scripts/seed_sql_data.py
```

## 7. Ingest vector data (Pinecone)
```bash
python scripts/ingest.py
```

## 8. Run the API server
```bash
uvicorn main:app --reload
```

---

# 🔥 API Usage

## Chat endpoint
- `POST /chat`

### Request
```json
{
  "question": "What is your refund policy?"
}
```

### Response
```json
{
  "question": "What is your refund policy?",
  "route": "vector",
  "answer": "Refunds are allowed within 30 days of purchase..."
}
```

---

# 🧠 Routing Logic

## SQL examples
- Total revenue this month
- Top 5 customers
- Orders in last 7 days
- Average order value

## Vector examples
- What is refund policy?
- Explain warranty coverage
- How does product X work?

---

# 🔐 SQL Safety Layer

The system enforces:
- Only `SELECT` queries are allowed
- Prohibited SQL keywords:
  - `INSERT`
  - `UPDATE`
  - `DELETE`
  - `DROP`
  - `ALTER`

---

# 📊 Design Decisions

1. **No LangChain SQL Agent**
   - Custom SQL pipeline for full control
   - Transparent evaluation of SQL generation
   - Explicit validation before execution

2. **Hybrid Router**
   - Rule-based fast routing for clear cases
   - LLM fallback for ambiguous queries
   - Strict enforcement of pipeline boundaries

3. **Strict separation**
   - SQL pipeline never touches the vector store
   - Vector pipeline never runs SQL queries

---

# 👨‍💻 Tech Stack

- LangGraph
- Mistral AI
- Pinecone
- PostgreSQL
- FastAPI
- SentenceTransformers
- Psycopg2