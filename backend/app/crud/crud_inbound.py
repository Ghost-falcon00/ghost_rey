from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.crud.base import CRUDBase
from app.models.inbound import Inbound
from app.schemas.inbound import InboundCreate, InboundUpdate

class CRUDInbound(CRUDBase[Inbound, InboundCreate, InboundUpdate]):
    async def get_by_port(self, db: AsyncSession, *, port: int) -> Optional[Inbound]:
        result = await db.execute(select(Inbound).filter(Inbound.port == port))
        return result.scalars().first()
    
    async def get_by_protocol(self, db: AsyncSession, protocol: str) -> List[Inbound]:
        result = await db.execute(select(Inbound).filter(Inbound.protocol == protocol))
        return result.scalars().all()

inbound = CRUDInbound(Inbound)
