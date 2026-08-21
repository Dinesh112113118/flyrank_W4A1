import unittest
from unittest.mock import patch, MagicMock
from app.main import app

class TestSupabaseAuthAPI(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_public_info(self):
        response = self.client.get("/public/info")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data.get("message"), "Welcome stranger! This info is public.")

    def test_protected_profile_no_token(self):
        response = self.client.get("/protected/profile")
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data.get("error"), "Access token required")

    def test_signup_missing_fields(self):
        response = self.client.post("/auth/signup", json={"email": ""})
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertEqual(data.get("error"), "Email and password are required")

    def test_login_missing_fields(self):
        response = self.client.post("/auth/login", json={"password": "123"})
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertEqual(data.get("error"), "Email and password are required")

    def test_protected_profile_invalid_token(self):
        response = self.client.get(
            "/protected/profile",
            headers={"Authorization": "Bearer invalid_token_123"}
        )
        self.assertEqual(response.status_code, 401)
        data = response.get_json()
        self.assertEqual(data.get("error"), "Invalid or expired token")

    @patch("app.routes.supabase")
    def test_signup_success(self, mock_supabase):
        mock_user = MagicMock()
        mock_user.id = "user-123"
        mock_user.email = "test@example.com"
        mock_user.created_at = "2026-08-21T00:00:00Z"
        mock_user.model_dump.return_value = {
            "id": "user-123",
            "email": "test@example.com",
            "created_at": "2026-08-21T00:00:00Z"
        }
        mock_response = MagicMock()
        mock_response.user = mock_user
        mock_supabase.auth.sign_up.return_value = mock_response

        response = self.client.post(
            "/auth/signup",
            json={"email": "test@example.com", "password": "password123"}
        )
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertIn("user", data)
        self.assertEqual(data["user"]["email"], "test@example.com")

    @patch("app.routes.supabase")
    def test_login_success(self, mock_supabase):
        mock_session = MagicMock()
        mock_session.access_token = "mock_access_jwt_token"
        mock_session.refresh_token = "mock_refresh_jwt_token"

        mock_user = MagicMock()
        mock_user.id = "user-123"
        mock_user.email = "test@example.com"
        mock_user.model_dump.return_value = {
            "id": "user-123",
            "email": "test@example.com"
        }

        mock_auth_res = MagicMock()
        mock_auth_res.session = mock_session
        mock_auth_res.user = mock_user
        mock_supabase.auth.sign_in_with_password.return_value = mock_auth_res

        response = self.client.post(
            "/auth/login",
            json={"email": "test@example.com", "password": "password123"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data.get("access_token"), "mock_access_jwt_token")
        self.assertEqual(data.get("refresh_token"), "mock_refresh_jwt_token")

    @patch("app.middleware.supabase")
    def test_protected_profile_success(self, mock_supabase):
        mock_user = MagicMock()
        mock_user.id = "user-123"
        mock_user.email = "test@example.com"
        mock_user.created_at = "2026-08-21T00:00:00Z"
        mock_user.model_dump.return_value = {
            "id": "user-123",
            "email": "test@example.com",
            "created_at": "2026-08-21T00:00:00Z"
        }
        mock_res = MagicMock()
        mock_res.user = mock_user
        mock_supabase.auth.get_user.return_value = mock_res

        response = self.client.get(
            "/protected/profile",
            headers={"Authorization": "Bearer mock_valid_token"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data.get("email"), "test@example.com")
        self.assertEqual(data.get("id"), "user-123")

    @patch("app.middleware.supabase")
    def test_protected_dashboard_success(self, mock_supabase):
        mock_user = MagicMock()
        mock_user.id = "user-123"
        mock_res = MagicMock()
        mock_res.user = mock_user
        mock_supabase.auth.get_user.return_value = mock_res

        response = self.client.get(
            "/protected/dashboard",
            headers={"Authorization": "Bearer mock_valid_token"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data.get("user_id"), "user-123")

    @patch("app.middleware.supabase")
    @patch("app.routes.supabase")
    def test_logout_success(self, mock_routes_supabase, mock_mw_supabase):
        mock_user = MagicMock()
        mock_user.id = "user-123"
        mock_res = MagicMock()
        mock_res.user = mock_user
        mock_mw_supabase.auth.get_user.return_value = mock_res

        response = self.client.post(
            "/auth/logout",
            headers={"Authorization": "Bearer mock_valid_token"}
        )
        self.assertEqual(response.status_code, 204)

    def test_swagger_ui_endpoint(self):
        response = self.client.get("/docs")
        self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()
