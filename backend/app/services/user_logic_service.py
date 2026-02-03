from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.crud import user as crud_user
from app.models.user import User

class UserLogicService:
    def __init__(self):
        pass

    async def check_user_status(self, db: AsyncSession, user_id: int) -> bool:
        """
        Checks if user is valid (not expired, not over limit).
        Disables user if conditions met.
        Returns: True if active, False if disabled/expired.
        """
        user = await crud_user.get(db, id=user_id)
        if not user or not user.is_active:
            return False

        # 1. Check Expiration
        if user.expire_date and user.expire_date < datetime.utcnow():
            await self.disable_user(db, user, "expired")
            return False

        # 2. Check Traffic Limit
        if user.traffic_limit > 0 and user.used_traffic >= user.traffic_limit:
            await self.disable_user(db, user, "traffic_limit_reached")
            return False

        return True

    async def disable_user(self, db: AsyncSession, user: User, reason: str):
        print(f"Disabling user {user.username}: {reason}")
        # We might want to store the reason in a log or a specific field later
        await crud_user.update(db, db_obj=user, obj_in={"is_active": False})
    
    async def add_traffic(self, db: AsyncSession, user_id: int, bytes_used: int):
        """Adds traffic to user and checks limits."""
        user = await crud_user.get(db, id=user_id)
        if not user:
            return
            
        new_usage = user.used_traffic + bytes_used
        await crud_user.update(db, db_obj=user, obj_in={"used_traffic": new_usage})
        
        # Re-check status after update
        await self.check_user_status(db, user_id)

user_logic = UserLogicService()
