from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud import inbound as crud_inbound
from app.schemas.inbound import Inbound, InboundCreate, InboundUpdate
from app.services.core_manager import CoreManager

router = APIRouter()

@router.get("/", response_model=List[Inbound])
async def read_inbounds(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    """Read all inbounds."""
    return await crud_inbound.get_multi(db, skip=skip, limit=limit)

@router.post("/", response_model=Inbound)
async def create_inbound(
    *,
    db: AsyncSession = Depends(deps.get_db),
    inbound_in: InboundCreate,
    apply: bool = True
) -> Any:
    """Create new inbound. If apply=True, regenerates core config."""
    inbound = await crud_inbound.create(db=db, obj_in=inbound_in)
    if apply:
        # Placeholder for actual logic: 
        # 1. Fetch all enabled inbounds
        # 2. Build config (Xray or Singbox)
        # 3. Write file & Restart
        # For MVP, we'll just log it.
        print(f"Applying config for {inbound.protocol}...")
    return inbound

@router.delete("/{id}", response_model=Inbound)
async def delete_inbound(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int
) -> Any:
    """Delete an inbound."""
    inbound = await crud_inbound.get(db=db, id=id)
    if not inbound:
        raise HTTPException(status_code=404, detail="Inbound not found")
    inbound = await crud_inbound.remove(db=db, id=id)
    return inbound
