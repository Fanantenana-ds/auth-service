# from typing import List, Optional
# from datetime import datetime

# class User:
#     """User model (simulation - remplace par BDD plus tard)"""
    
#     def __init__(self, id: str, username: str, email: str, password_hash: str, 
#                  full_name: str, role: str, permissions: List[str], is_active: bool = True):
#         self.id = id
#         self.username = username
#         self.email = email
#         self.password_hash = password_hash
#         self.full_name = full_name
#         self.role = role
#         self.permissions = permissions
#         self.is_active = is_active
#         self.created_at = datetime.utcnow()
#         self.updated_at = datetime.utcnow()
    
#     def to_dict(self) -> dict:
#         """Convert user to dictionary"""
#         return {
#             "id": self.id,
#             "username": self.username,
#             "email": self.email,
#             "full_name": self.full_name,
#             "role": self.role,
#             "permissions": self.permissions,
#             "is_active": self.is_active,
#             "created_at": self.created_at.isoformat(),
#             "updated_at": self.updated_at.isoformat()
#         }

# # Base de données simulée (à remplacer par une vraie BDD)
# USERS_DB = {}

# def init_demo_users():
#     """Initialize demo users"""
#     from app.core.security import security_manager
    
#     demo_users = [
#         User(
#             id="1",
#             username="jean_dupont",
#             email="jean@example.com",
#             password_hash=security_manager.hash_password("password123"),
#             full_name="Jean Dupont",
#             role="user",
#             permissions=["read:account", "write:account"]
#         ),
#         User(
#             id="2",
#             username="marie_martin",
#             email="marie@example.com",
#             password_hash=security_manager.hash_password("password123"),
#             full_name="Marie Martin",
#             role="user",
#             permissions=["read:account"]
#         ),
#         User(
#             id="3",
#             username="admin",
#             email="admin@example.com",
#             password_hash=security_manager.hash_password("admin123"),
#             full_name="Administrator",
#             role="admin",
#             permissions=["*"]  # All permissions
#         )
#     ]
    
#     for user in demo_users:
#         USERS_DB[user.username] = user
#         USERS_DB[user.email] = user

# # Initialize demo users
# init_demo_users()


from typing import List, Optional
from datetime import datetime

class User:
    """User model"""
    
    def __init__(self, id: str, username: str, email: str, password_hash: str, 
                 full_name: str, role: str, permissions: List[str], is_active: bool = True):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.full_name = full_name
        self.role = role
        self.permissions = permissions
        self.is_active = is_active
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "full_name": self.full_name,
            "role": self.role,
            "permissions": self.permissions,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }

# Base de données simulée
USERS_DB = {}

def init_demo_users():
    """Initialize demo users"""
    from app.core.security import security_manager
    
    # Demo users
    demo_users_data = [
        {
            "id": "1",
            "username": "jean_dupont",
            "email": "jean@example.com",
            "password": "password123",
            "full_name": "Jean Dupont",
            "role": "user",
            "permissions": ["read:account", "write:account"]
        },
        {
            "id": "2",
            "username": "marie_martin",
            "email": "marie@example.com",
            "password": "password123",
            "full_name": "Marie Martin",
            "role": "user",
            "permissions": ["read:account"]
        },
        {
            "id": "3",
            "username": "admin",
            "email": "admin@example.com",
            "password": "admin123",
            "full_name": "Administrator",
            "role": "admin",
            "permissions": ["*"]
        }
    ]
    
    for user_data in demo_users_data:
        password_hash = security_manager.hash_password(user_data["password"])
        user = User(
            id=user_data["id"],
            username=user_data["username"],
            email=user_data["email"],
            password_hash=password_hash,
            full_name=user_data["full_name"],
            role=user_data["role"],
            permissions=user_data["permissions"]
        )
        USERS_DB[user.username] = user
        USERS_DB[user.email] = user
        print(f"✅ User created: {user.username}")