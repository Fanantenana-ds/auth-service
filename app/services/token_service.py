from typing import Optional
from app.core.database import redis_client

class TokenService:
    
    async def blacklist_token(self, token: str, ttl: int):
        """Blacklist a token"""
        await redis_client.blacklist_token(token, ttl)
    
    async def is_token_blacklisted(self, token: str) -> bool:
        """Check if token is blacklisted"""
        return await redis_client.is_blacklisted(token)
    
    async def store_token(self, user_id: str, token: str, ttl: int):
        """Store token for user"""
        await redis_client.set_token(user_id, token, ttl)
    
    async def get_user_token(self, user_id: str) -> Optional[str]:
        """Get current token for user"""
        return await redis_client.get_token(user_id)
    
    async def revoke_all_user_tokens(self, user_id: str):
        """Revoke all tokens for a user"""
        token = await redis_client.get_token(user_id)
        if token:
            ttl = await redis_client.get_token_ttl(user_id)
            if ttl > 0:
                await redis_client.blacklist_token(token, ttl)
        await redis_client.delete_token(user_id)

token_service = TokenService()