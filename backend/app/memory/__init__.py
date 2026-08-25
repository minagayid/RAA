from typing import Any

from fastapi import APIRouter, HTTPException

from app.memory.store import MEMORY, get_memory, store_memory

router = APIRouter()


@router.post("/remember")
async def remember(key: str, value: str, metadata: dict[str, Any] | None = None):
    if not key:
        raise HTTPException(status_code=400, detail="key is required")
    return store_memory(key=key, value=value, metadata=metadata)


@router.get("/recall/{key}")
async def recall(key: str):
    record = get_memory(key)
    if record is None:
        raise HTTPException(status_code=404, detail="memory not found")
    return record


@router.get("/list")
async def list_memories():
    return {"memories": sorted(MEMORY.values(), key=lambda record: record["created_at"])}
