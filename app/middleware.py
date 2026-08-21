from functools import wraps
from flask import request, jsonify, g
from app.supabase_client import supabase

def require_auth(f):
    """
    Middleware decorator to inspect Authorization Bearer token,
    verify validity with Supabase auth SDK, and attach user object to Flask context g.user.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return jsonify({"error": "Access token required"}), 401
        
        parts = auth_header.split(" ", 1)
        if len(parts) < 2 or not parts[1].strip():
            return jsonify({"error": "Access token required"}), 401
        
        token = parts[1].strip()

        try:
            user_response = supabase.auth.get_user(token)
            if not user_response or not user_response.user:
                return jsonify({"error": "Invalid or expired token"}), 401
            
            g.user = user_response.user
            g.token = token
        except Exception:
            return jsonify({"error": "Invalid or expired token"}), 401

        return f(*args, **kwargs)

    return decorated_function
