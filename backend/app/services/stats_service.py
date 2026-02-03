from typing import Dict

class StatsService:
    def __init__(self):
        pass

    async def get_system_stats(self) -> Dict[str, float]:
        """Returns CPU, RAM usage"""
        import psutil
        return {
            "cpu": psutil.cpu_percent(interval=None),
            "ram": psutil.virtual_memory().percent
        }

    async def get_traffic_stats(self) -> Dict[str, int]:
        """
        Retrieves traffic usage per user/inbound.
        Ideally querying Xray/Sing-box API.
        """
        # Placeholder: Implement gRPC call to Core
        return {
            "inbound-1": 1024 * 1024 * 50, # 50 MB
            "user-1": 1024 * 1024 * 10 
        }
