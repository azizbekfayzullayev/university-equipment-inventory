from .main_yuk_routes import main_yuk_bp
from .yuk_turi_routes import yuk_turi_bp
from .texnika_routes import texnika_bp
from .parametr_routes import parametr_bp
from .yuk_berilgan_routes import yuk_berilgan_bp
from .auth_routes import auth_bp
from .admin_routes import admin_bp
from swagger_config.swagger_setup import swagger_bp
from .hemis_user_routes import hemis_user_bp


def register_routes(app):
    app.register_blueprint(main_yuk_bp)
    app.register_blueprint(yuk_turi_bp)
    app.register_blueprint(texnika_bp)
    app.register_blueprint(parametr_bp)
    app.register_blueprint(yuk_berilgan_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(swagger_bp)
    app.register_blueprint(hemis_user_bp)

