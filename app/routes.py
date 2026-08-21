from flask import Blueprint, request, jsonify, g
from app.supabase_client import supabase
from app.middleware import require_auth

routes_bp = Blueprint("routes", __name__)

def serialize_user(user):
    """Safely convert a Supabase User object or dict into a JSON serializable dict."""
    if user is None:
        return None
    if hasattr(user, "model_dump"):
        return user.model_dump()
    if hasattr(user, "__dict__"):
        return {k: v for k, v in user.__dict__.items() if not k.startswith("_")}
    if isinstance(user, dict):
        return user
    return str(user)


@routes_bp.route("/auth/signup", methods=["POST"])
def signup():
    """
    User Signup Endpoint
    ---
    tags:
      - Authentication
    summary: Register a new user with email and password
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - email
            - password
          properties:
            email:
              type: string
              example: test@example.com
            password:
              type: string
              example: password123
    responses:
      201:
        description: User created successfully
      400:
        description: Missing required fields or registration error
    """
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password or not str(email).strip() or not str(password).strip():
        return jsonify({"error": "Email and password are required"}), 400

    try:
        auth_response = supabase.auth.sign_up({"email": email, "password": password})
        if auth_response.user is None:
            return jsonify({"error": "Registration failed"}), 400
        
        user_data = serialize_user(auth_response.user)
        return jsonify({"user": user_data}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@routes_bp.route("/auth/login", methods=["POST"])
def login():
    """
    User Login Endpoint
    ---
    tags:
      - Authentication
    summary: Authenticate user and obtain access and refresh tokens
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - email
            - password
          properties:
            email:
              type: string
              example: test@example.com
            password:
              type: string
              example: password123
    responses:
      200:
        description: Login successful, returns tokens and user profile
      400:
        description: Empty or missing required fields
      401:
        description: Invalid login credentials
    """
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password or not str(email).strip() or not str(password).strip():
        return jsonify({"error": "Email and password are required"}), 400

    try:
        auth_response = supabase.auth.sign_in_with_password({"email": email, "password": password})
        if not auth_response or not auth_response.session:
            return jsonify({"error": "Invalid login credentials"}), 401
        
        session = auth_response.session
        user = auth_response.user

        return jsonify({
            "access_token": session.access_token,
            "refresh_token": session.refresh_token,
            "user": serialize_user(user)
        }), 200
    except Exception:
        return jsonify({"error": "Invalid login credentials"}), 401


@routes_bp.route("/public/info", methods=["GET"])
def public_info():
    """
    Public Info Endpoint
    ---
    tags:
      - Public
    summary: Unauthenticated public access point
    responses:
      200:
        description: Public message returned successfully
    """
    return jsonify({"message": "Welcome stranger! This info is public."}), 200


@routes_bp.route("/protected/profile", methods=["GET"])
@require_auth
def protected_profile():
    """
    Protected User Profile Endpoint
    ---
    tags:
      - Protected
    summary: Get authenticated user profile metadata
    security:
      - BearerAuth: []
    responses:
      200:
        description: User profile metadata retrieved
      401:
        description: Token missing, invalid, or expired
    """
    user_data = serialize_user(g.user)
    return jsonify({
        "id": getattr(g.user, "id", None),
        "email": getattr(g.user, "email", None),
        "created_at": getattr(g.user, "created_at", None),
        "user": user_data
    }), 200


@routes_bp.route("/protected/dashboard", methods=["GET"])
@require_auth
def protected_dashboard():
    """
    Protected Dashboard Endpoint
    ---
    tags:
      - Protected
    summary: Access protected dashboard resource
    security:
      - BearerAuth: []
    responses:
      200:
        description: Dashboard details retrieved
      401:
        description: Token missing, invalid, or expired
    """
    return jsonify({
        "message": "Welcome to the protected dashboard!",
        "user_id": getattr(g.user, "id", None)
    }), 200


@routes_bp.route("/auth/logout", methods=["POST"])
@require_auth
def logout():
    """
    User Logout Endpoint
    ---
    tags:
      - Authentication
    summary: Revoke session and sign out user
    security:
      - BearerAuth: []
    responses:
      204:
        description: Successfully logged out (No Content)
      401:
        description: Token missing, invalid, or expired
    """
    try:
        supabase.auth.sign_out()
    except Exception:
        pass
    return "", 204
