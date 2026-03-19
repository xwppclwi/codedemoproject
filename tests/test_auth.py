"""认证模块测试"""
import pytest
from src.auth import AuthManager

class TestAuthManager:
    def setup_method(self):
        self.auth = AuthManager("test-secret")

    def test_register_success(self):
        result = self.auth.register("testuser", "password123")
        assert result["success"] is True

    def test_register_duplicate(self):
        self.auth.register("testuser", "password123")
        result = self.auth.register("testuser", "password123")
        assert result["success"] is False

    def test_login_success(self):
        self.auth.register("testuser", "password123")
        result = self.auth.login("testuser", "password123")
        assert result["success"] is True
        assert "token" in result

    def test_login_wrong_password(self):
        self.auth.register("testuser", "password123")
        result = self.auth.login("testuser", "wrongpassword")
        assert result["success"] is False
