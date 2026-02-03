from flask import Blueprint, render_template, current_app, redirect, url_for
from user_func import get_userInfo, get_users

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def home():
    """
    Render main.html template with required context variables.
    No OAuth or session/token usage.
    """
    # Get user info (demo user from first row of users table)
    user_info = get_userInfo()

    # Get users list and hemis_ids list
    users, hemis_ids = get_users()
    
    # Use test client to make internal requests to get data
    with current_app.test_client() as client:
        # Get yuk_turi data (all records)
        yuk_turi_response = client.get('/api/yuk-turi-all')
        yuk_turi = yuk_turi_response.get_json() if yuk_turi_response.status_code == 200 else {"data": []}
        
        # Get parametr data (all records)
        parametr_response = client.get('/api/parametr-all')
        parametr = parametr_response.get_json() if parametr_response.status_code == 200 else {"data": []}
        
        # Get sectors data
        try:
            sectors_response = client.get('/get-all-sector')
            get_all_sectors_data = sectors_response.get_json() if sectors_response.status_code == 200 else []
        except Exception:
            get_all_sectors_data = []
        
        # Get main_yuk table data (first page)
        table_data_response = client.get('/api/main_yuk?page=1&per_page=5')
        table_data = table_data_response.get_json() if table_data_response.status_code == 200 else {"data": [], "pagination": {}}
    
    return render_template(
        'main.html',
        user_info=user_info,
        users=users,
        hemis_ids=hemis_ids,
        yuk_turi=yuk_turi,
        parametr=parametr,
        get_all_sectors=get_all_sectors_data,
        table_data=table_data
    )


@auth_bp.route("/profile")
def profile():
    """
    Backwards-compatible alias for the old profile route.
    Simply renders the same content as home() so existing
    templates using url_for('auth.profile') keep working.
    """
    return home()

@auth_bp.route("/yuk")
def yuk():
    """
    Render yuk_berilgan.html template with required context variables.
    No OAuth or session/token usage.
    """
    # Get user info (demo user from first row of users table)
    user_info = get_userInfo()
    # Also provide hemis_ids for base template condition
    _, hemis_ids = get_users()

    # Use test client to make internal request to get yuk_berilgan data
    with current_app.test_client() as client:
        table_data_response = client.get('/api/yuk_berilgan?page=1')
        table_data = table_data_response.get_json() if table_data_response.status_code == 200 else {"data": [], "pagination": {}}
    
    return render_template(
        'yuk_berilgan.html',
        user_info=user_info,
        hemis_ids=hemis_ids,
        table_data=table_data
    )


@auth_bp.route("/logout")
def logout():
    """
    Public version logout:
    there is no session to clear, so just redirect home.
    This keeps existing templates using url_for('auth.logout') working.
    """
    return redirect(url_for("auth.home"))

