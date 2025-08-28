# run just 1 time to create a collection

from qdrant_client.http import models
from qdrant_client.models import Distance
from qdrant_client import QdrantClient
import os
from dotenv import load_dotenv

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()
client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
    ) 

def create_collections(collectionName: str) -> bool:
    try:
        client.create_collection(
            collection_name=collectionName,
            vectors_config=models.VectorParams(
                size=1024, 
                distance=Distance.COSINE
            ),
            shard_number=1,
            sharding_method=models.ShardingMethod.AUTO,
            hnsw_config=models.HnswConfigDiff(
                m=16,               # Reduced from 24 for better balance
                ef_construct=200,   # Adjusted for better build time
                full_scan_threshold=10000,  # Increased for better performance
                on_disk=True
            ),
            optimizers_config=models.OptimizersConfigDiff(
                deleted_threshold=0.2,  # Trigger optimization when 20% points are deleted
                vacuum_min_vector_number=1000,  # Minimum vectors to start vacuum
                default_segment_number=2  # Number of segments to store points
            ),
            on_disk_payload=True,  # Changed to True for better memory usage
            timeout=60  # Increased timeout for larger collections
        )
        logger.info(f"Collection {collectionName} created successfully.")
        return True
    except Exception as e:
        logger.error(f"Error creating collection: {e}")
        return False

if __name__ == "__main__":
    create_collections("TestingCollection")