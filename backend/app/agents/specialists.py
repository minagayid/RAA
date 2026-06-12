from typing import Dict
from fastapi import APIRouter

router = APIRouter()
@router.get("/{kind}")
async def get_specialist(kind: str):
    return {"kind": kind, "name": f"{kind.capitalize()} Specialist", "active": True}
