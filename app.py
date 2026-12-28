from flask import Flask
from flask_cors import CORS
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from routes import register_routes
from swagger_config.swagger_setup import swaggerui_bp

load_dotenv(override=True)

app = Flask(__name__, template_folder="frontend/templates", static_folder="frontend/static")
app.permanent_session_lifetime = timedelta(minutes=30)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")
CORS(app)


@app.context_processor
def inject_current_year():
    return {"current_year": datetime.now().year}


app.register_blueprint(swaggerui_bp, url_prefix="/swagger")
register_routes(app)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
