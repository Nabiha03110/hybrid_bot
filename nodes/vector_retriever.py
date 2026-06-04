from services.embeddings import embeddings
from services.pinecone import index
from langchain_pinecone import PineconeVectorStore



def vector_retriever(state):

    query = state["question"]
    vector_store = PineconeVectorStore(index=index, embedding=embeddings)

    retriever = vector_store.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={"k": 1, "score_threshold": 0.4},
)
    docs = retriever.invoke(query)
    
    return {
        **state,
        "docs": docs
    }