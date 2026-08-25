import time
import uuid

MEMORY: dict[str, dict] = {}

def store_memory(key: str, value: str, metadata: dict | None = None) -> dict:
    record = {
        "id": str(uuid.uuid4()),
        "key": key,
        "value": value,
        "metadata": metadata or {},
        "created_at": time.time(),
    }
    MEMORY[key] = record
    return record

def get_memory(key: str) -> dict | None:
    record = MEMORY.get(key)
    if not record:
        return None
    return {k: record[k] for k in record}
