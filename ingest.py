# hard coded data ingestion script

import os
import logging
from qdrant_client import QdrantClient
from qdrant_client.http import models
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# -------------------
# Setup
# -------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load secrets
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Clients
qdrant = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
openai_client = OpenAI(api_key=OPENAI_API_KEY)

# -------------------
# Function to generate embedding
# -------------------
def get_embedding(text: str):
    response = openai_client.embeddings.create(
        model="text-embedding-3-small",  # 1024 dimensions
        input=text,
        dimensions=1024
    )
    return response.data[0].embedding

# -------------------
# Sample Data (Legal Qs)
# -------------------
questions = [
    {
        "id": 1,
        "text": "What is the procedure to file a writ petition in the High Court?",
        "metadata": {
            "category": "legal_procedure",
            "difficulty": "intermediate",
            "source": "Legal Handbook"
        }
    },
    {
        "id": 2,
        "text": "Explain the difference between bail and anticipatory bail.",
        "metadata": {
            "category": "criminal_law",
            "difficulty": "beginner",
            "source": "Law Notes"
        }
    },
    {
        "id": 3,
        "text": "What are the fundamental rights guaranteed under the Indian Constitution?",
        "metadata": {
            "category": "constitutional_law",
            "difficulty": "beginner",
            "source": "Constitution Book"
        }
    }
]

# -------------------
# Ingest into Qdrant
# -------------------
points = []
for q in questions:
    embedding = get_embedding(q["text"])
    points.append(
        models.PointStruct(
            id=q["id"],
            vector=embedding,
            payload={
                "question": q["text"],
                **q["metadata"]  # spread dummy info into payload
            }
        )
    )

qdrant.upsert(
    collection_name="TestingCollection",
    points=points
)

logger.info("✅ Data ingestion completed! Questions added to Qdrant.")