from typing import Optional, Dict, Any
from pydantic import BaseModel

# Shared properties
class InboundBase(BaseModel):
    remark: Optional[str] = None
    port: Optional[int] = None
    protocol: Optional[str] = None # vless, vmess, hysteria2
    settings: Optional[Dict[str, Any]] = None
    stream_settings: Optional[Dict[str, Any]] = None
    enable: bool = True

# Properties to receive on creation
class InboundCreate(InboundBase):
    remark: str
    port: int
    protocol: str
    settings: Dict[str, Any]

# Properties to receive on update
class InboundUpdate(InboundBase):
    pass

# Properties shared by models stored in DB
class InboundInDBBase(InboundBase):
    id: int

    class Config:
        orm_mode = True

# Properties to return to client
class Inbound(InboundInDBBase):
    pass
