from flasgger import Swagger

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "Supabase Auth Guard API",
        "description": "Secure REST API powered by Python, Flask, and Supabase Authentication.",
        "version": "1.0.0"
    },
    "basePath": "/",
    "schemes": [
        "http",
        "https"
    ],
    "securityDefinitions": {
        "BearerAuth": {
            "type": "apiKey",
            "name": "Authorization",
            "in": "header",
            "description": "Enter your bearer token in the format: Bearer <JWT_ACCESS_TOKEN>"
        }
    }
}

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec",
            "route": "/apispec.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/docs"
}

def init_swagger(app):
    return Swagger(app, template=swagger_template, config=swagger_config)
