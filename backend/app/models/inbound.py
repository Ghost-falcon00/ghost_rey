from sqlalchemy import Boolean, Column, Integer, String, Text, JSON, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Inbound(Base):
    id = Column(Integer, primary_key=True, index=True)
    remark = Column(String, index=True)
    port = Column(Integer, unique=True, index=True)
    protocol = Column(String, nullable=False) # vless, vmess, hysteria2, tuic
    
    # Config details
    settings = Column(JSON, nullable=False) # JSON for flexible protocol settings
    stream_settings = Column(JSON, nullable=True) # Transport settings (tcp, ws, grpc, reality)
    
    # Status
    enable = Column(Boolean(), default=True)
    
    # Ownership (Optional, if we want per-user inbounds or shared)
    # For now, Inbounds are system-wide, Users function as "Clients" within Inbounds.
