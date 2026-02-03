import json
from flask import Blueprint, Response
from flask_swagger_ui import get_swaggerui_blueprint
from dotenv import load_dotenv

load_dotenv()

# Swagger UI Configuration (public, no auth)
SWAGGER_URL = "/swagger"
API_URL = "/static/swagger.json"

swaggerui_bp = get_swaggerui_blueprint(SWAGGER_URL, API_URL)
swagger_bp = Blueprint('swagger', __name__)


@swagger_bp.route('/static/swagger.json')
def swagger_spec():
    """Serve Swagger JSON dynamically."""
    with open("frontend/static/swagger.json", "r") as f:  # Adjust path if needed
        swagger_data = json.load(f)
    return Response(json.dumps(swagger_data), mimetype="application/json")
