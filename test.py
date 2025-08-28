# testing if connection to Qdrant Cloud is successful

import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient


import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")

# Initialize Qdrant client
client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

# Test connection
try:
    collections = client.get_collections()
    logger.info(f"✅ Connected to Qdrant Cloud. Available collections: {collections}")
except Exception as e:
    logger.error(f"❌ Connection failed: {e}")