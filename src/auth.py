"""用户认证模块

提供用户注册、登录、JWT认证功能
"""
import jwt
from datetime import datetime, timedelta
from typing import Optional

class AuthManager:
    """认证管理器"""

    def __init__(self, secret_key: str):
        self.secret_key = secret_key
        self.users = {}  # 模拟用户存储

    def register(self, username: str, password: str) -> dict:
        """用户注册"""
        if username in self.users:
            return {"success": False, "error": "用户已存在"}

        self.users[username] = {
            "password": self._hash_password(password),
            "created_at": datetime.now()
        }
        return {"success": True, "message": "注册成功"}

    def login(self, username: str, password: str) -> dict:
        """用户登录"""
        user = self.users.get(username)
        if not user or user["password"] != self._hash_password(password):
            return {"success": False, "error": "用户名或密码错误"}

        token = self._generate_token(username)
        return {"success": True, "token": token}

    def _hash_password(self, password: str) -> str:
        """密码哈希（简化版）"""
        return f"hash_{password}"

    def _generate_token(self, username: str) -> str:
        """生成JWT令牌"""
        payload = {
            "username": username,
            "exp": datetime.now() + timedelta(hours=24)
        }
        return jwt.encode(payload, self.secret_key, algorithm="HS256")
