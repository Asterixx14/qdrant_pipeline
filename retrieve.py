# retrieval pipeline to test from the collection

from qdrant_client import QdrantClient
from qdrant_client.models import Filter, FieldCondition, MatchValue
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Load secrets
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize Qdrant & OpenAI
qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
openai_client = OpenAI(api_key=OPENAI_API_KEY)

COLLECTION_NAME = "TestingCollection"

def get_embedding(text: str):
    response = openai_client.embeddings.create(
        model="text-embedding-3-small",  # 1024-dim
        input=text,
        dimensions=1024
    )
    return response.data[0].embedding

def search(query: str, top_k: int = 5):
    # Convert query into embedding
    query_vector = get_embedding(query)

    # Search in Qdrant
    hits = qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=top_k
    )

    print(f"\n🔎 Query: {query}")
    print(f"Top {top_k} results:\n")
    for i, hit in enumerate(hits, start=1):
        print(f"{i}. Score: {hit.score:.4f}")
        print(f"   ID: {hit.id}")
        print(f"   Metadata: {hit.payload}\n")

if __name__ == "__main__":
    # Example queries
    search("What is AI?", top_k=3)
    search("Tell me about Machine Learning", top_k=3)