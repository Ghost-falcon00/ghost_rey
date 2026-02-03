from sqlalchemy import Boolean, Column, Integer, String, DateTime, BigInteger
from sqlalchemy.sql import func
from app.db.base_class import Base

class User(Base):
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean(), default=True)
    is_superuser = Column(Boolean(), default=False)
    
    # Traffic & Limitations
    traffic_limit = Column(BigInteger, default=0) # 0 means unlimited
    used_traffic = Column(BigInteger, default=0)
    expire_date = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
