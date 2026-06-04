from uuid import uuid4
from pathlib import Path
import sys
ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT_DIR))
from langchain_text_splitters import RecursiveCharacterTextSplitter
from ingestion.pdf_loader import load_pdf
from services.embeddings import embeddings
from services.pinecone import index
from langchain_pinecone import PineconeVectorStore




splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=150
)

documents = []

# PDFs

pdf_files = [
    "data/documents/refund_policy.pdf",
    "data/documents/warranty_policy.pdf",
    "data/documents/faq.pdf"
]

for file in pdf_files:

    docs = load_pdf(file)

    chunks = splitter.split_documents(docs)

    documents.extend(chunks)


# Pinecone upsert

vector_store = PineconeVectorStore(index=index, embedding=embeddings)
uuids = [str(uuid4()) for _ in range(len(documents))]
vector_store.add_documents(documents=documents, ids=uuids)

print("Ingestion completed.")