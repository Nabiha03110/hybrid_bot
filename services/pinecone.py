from pinecone import Pinecone
from config import PINECONE_API_KEY, PINECONE_INDEX
from pinecone import ServerlessSpec
pc = Pinecone(api_key=PINECONE_API_KEY)

index_name = PINECONE_INDEX 

if not pc.has_index(index_name):
    pc.create_index(
        name=index_name,
        dimension=768,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

index = pc.Index(index_name)