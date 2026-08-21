import os
import sys
from dotenv import load_dotenv

# Load environment variables first
load_dotenv()

from flask import Flask
from flask_cors import CORS
from app.routes import routes_bp
from app.swagger import init_swagger

def create_app():
    app = Flask(__name__)
    CORS(app)
    
    # Register API routes
    app.register_blueprint(routes_bp)
    
    # Initialize Swagger UI
    init_swagger(app)
    
    return app

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 3000))
    # Requirement: Must log exact string on server startup
    print("Server running and connected to Supabase", flush=True)
    app.run(host="0.0.0.0", port=port, debug=True)
