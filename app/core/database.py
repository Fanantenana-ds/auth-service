from typing import Optional, Dict, Any

class RedisClient:
    """Redis client mock - tsy mila redis raha mbola tsy napetraka"""
    
    @staticmethod
    def set_token(user_id: str, token: str, ttl: int):
        """Store token - mock"""
        print(f"[MOCK] Token stored for user {user_id}")
        return True
    
    @staticmethod
    def get_token(user_id: str) -> Optional[str]:
        """Get token - mock"""
        print(f"[MOCK] Getting token for user {user_id}")
        return None
    
    @staticmethod
    def blacklist_token(token: str, ttl: int):
        """Blacklist token - mock"""
        print(f"[MOCK] Token blacklisted")
        return True
    
    @staticmethod
    def is_blacklisted(token: str) -> bool:
        """Check if token is blacklisted - mock"""
        return False
    
    @staticmethod
    def delete_token(user_id: str):
        """Delete token - mock"""
        print(f"[MOCK] Token deleted for user {user_id}")
        return True
    
    @staticmethod
    def get_token_ttl(user_id: str) -> int:
        """Get token TTL - mock"""
        return 3600

# Mamorona instance
redis_client = RedisClient()