from flask import Flask
from flask_cors import CORS
import os
from dotenv import load_dotenv
from datetime import timedelta
from routes import register_routes
from swagger_config.swagger_setup import swaggerui_bp  # Import from new file

load_dotenv(override=True)

app = Flask(__name__, template_folder='frontend/templates', static_folder='frontend/static')
app.permanent_session_lifetime = timedelta(minutes=30)
# Use a generic secret key for the public version; override via SECRET_KEY env in production
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")
CORS(app)

# Register Blueprints
app.register_blueprint(swaggerui_bp, url_prefix="/swagger")
register_routes(app)
