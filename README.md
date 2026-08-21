# 🏰 Supabase Auth Guard API

A secure, production-grade REST API built with **Python**, **Flask**, and **Supabase Authentication**. This project implements token-based authentication using JSON Web Tokens (JWT), reusable Flask middleware, protected routes, and interactive **Swagger UI** documentation with Bearer token authorization.

---

## 🚀 Features

- **User Authentication**: Sign Up (`POST /auth/signup`), Login (`POST /auth/login`), and Logout (`POST /auth/logout`).
- **Token Verification**: Validates JWT Access Tokens via Supabase Auth SDK.
- **Flask Middleware**: `@require_auth` decorator automatically verifies tokens, injects `g.user`, and guards protected endpoints.
- **Public & Protected Endpoints**: Seamless separation of public (`/public/info`) and protected resources (`/protected/profile`, `/protected/dashboard`).
- **Swagger UI Integration**: Interactive OpenAPI documentation accessible at `http://localhost:3000/docs` with `BearerAuth` padlock authorization.
- **Input Validation & Security**: Proper HTTP status codes (200, 201, 204, 400, 401) and strict environment secret protection via `.gitignore`.

---

## 🛠️ Tech Stack

- **Language**: Python 3.14+
- **Framework**: Flask & Flask-CORS
- **Authentication SDK**: `supabase` (Supabase Auth Client)
- **Documentation**: Flasgger (OpenAPI 2.0 / Swagger UI)
- **Environment Management**: `python-dotenv`

---

## 📋 API Reference

| Endpoint | Method | Auth Required | Description | Status Codes |
| :--- | :---: | :---: | :--- | :--- |
| `/public/info` | `GET` | ❌ No | Public welcome information | `200 OK` |
| `/auth/signup` | `POST` | ❌ No | Registers a new user with email & password | `201 Created`, `400 Bad Request` |
| `/auth/login` | `POST` | ❌ No | Authenticates user & returns JWT tokens | `200 OK`, `400 Bad Request`, `401 Unauthorized` |
| `/protected/profile` | `GET` | 🔒 Yes | Returns authenticated user details | `200 OK`, `401 Unauthorized` |
| `/protected/dashboard` | `GET` | 🔒 Yes | Accesses protected dashboard resource | `200 OK`, `401 Unauthorized` |
| `/auth/logout` | `POST` | 🔒 Yes | Revokes session & logs out user | `204 No Content`, `401 Unauthorized` |

---

## ⚙️ Environment Setup & Local Installation

### 1. Prerequisites
- Python 3.10+ installed on your machine.
- A free account at [Supabase.com](https://supabase.com) with a project created.

### 2. Obtain Supabase Keys
Find your Project URL and Anon Key in your Supabase Dashboard under:
`Project Settings -> API`

### 3. Clone Repository & Setup Environment
```bash
git clone <repository_url>
cd week3

# Create and activate virtual environment
python -m venv venv

# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Configure `.env`
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Fill in your credentials in `.env`:
```env
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_KEY=your_supabase_anon_key
PORT=3000
```

---

## 🏃 Running the Application

Start the Flask server:
```bash
python -m app.main
```
You should see the startup confirmation log:
```text
Server running and connected to Supabase
 * Running on http://0.0.0.0:3000
```

---

## 🧪 Testing with curl

### 1. Register a new user
```bash
curl -i -X POST http://localhost:3000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com", "password":"password123"}'
```

### 2. Log in to retrieve JWT access token
```bash
curl -i -X POST http://localhost:3000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com", "password":"password123"}'
```

### 3. Access public route
```bash
curl -i http://localhost:3000/public/info
```

### 4. Access protected profile (requires Bearer token)
```bash
curl -i http://localhost:3000/protected/profile \
  -H "Authorization: Bearer <PASTE_YOUR_ACCESS_TOKEN_HERE>"
```

### 5. Log out
```bash
curl -i -X POST http://localhost:3000/auth/logout \
  -H "Authorization: Bearer <PASTE_YOUR_ACCESS_TOKEN_HERE>"
```

---

## 📖 Swagger UI Interactive Documentation

Open your browser and navigate to:
```text
http://localhost:3000/docs
```
1. Click the **Authorize** lock button in the top right of the Swagger interface.
2. Enter your JWT token in the value field: `Bearer <YOUR_ACCESS_TOKEN>`.
3. Test protected endpoints directly from your browser!

---

## 🧪 Running Unit Tests

Run the unit test suite with mocking:
```bash
python -m unittest tests/test_routes.py
```
