from flask import Blueprint, render_template
from datetime import datetime
from middleware import auth_middleware
from .yuk_turi_routes import get_yuk_turi
from .parametr_routes import get_parametr
from .texnika_routes import get_texnika
from .texnika_routes import get_all_texnika
from user_func import get_userInfo, get_users

# Load environment variables

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
@auth_middleware
def admin():
    users = get_users()[0]
    hemis_ids = get_users()[1]
    user_info = get_userInfo()
    yuk_turi = get_yuk_turi().get_json()
    parametr = get_parametr().get_json()
    texnika = get_texnika().get_json()
    texnika_all = get_all_texnika().get_json()
    # print(parametr)
    # print(yuk_turi)
    print(texnika_all)
    
    return render_template(
        'admin_page.html',
        user_info=user_info,
        users=users,
        hemis_ids=hemis_ids,
        yuk_turi=yuk_turi,
        parametr=parametr,
        texnika = texnika,
        texnika_all=texnika_all,
        current_year=datetime.now().year
    )