from typing import Dict
from fastapi import APIRouter
from app.agents.specialists import router as specialists_router

router = APIRouter()
router.include_router(specialists_router, prefix="/specialists", tags=["specialists"])
