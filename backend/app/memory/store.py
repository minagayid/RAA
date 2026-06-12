import time
import uuid
from typing import Dict

MEMORY: Dict[str, Dict] = {}

def store_memory(key: str, value: str, metadata: Dict | None = None) -> Dict:
    record = {
        "id": str(uuid.uuid4()),
        "key": key,
        "value": value,
        "metadata": metadata or {},
        "created_at": time.time(),
    }
    MEMORY[key] = record
    return record

def get_memory(key: str) -> Dict | None:
    record = MEMORY.get(key)
    if not record:
        return None
    return {k: record[k] for k in record}
