from flask import Blueprint, request, jsonify
import requests
import hemis_calls
from middleware import auth_middleware
from dotenv import load_dotenv
import os

load_dotenv()

hemis_user_bp = Blueprint("hemis_user", __name__)


def _hemis_config():
    base_url = (os.getenv("HEMIS_URL") or "").rstrip("/")
    token = os.getenv("API_TOKEN")
    if not base_url or not token:
        return None, None
    return base_url, {"Authorization": f"Bearer {token}"}


def _missing_hemis_config():
    return jsonify({"error": "HEMIS_URL and API_TOKEN must be configured"}), 503


@hemis_user_bp.route("/api/hemis_user", methods=["GET"])
@auth_middleware
def get_hemis_user():
    jshir = request.args.get("jshir")
    pass_number = request.args.get("pass_number")
    data, status = hemis_calls.getHemis_user(jshir=jshir, pass_number=pass_number)
    return jsonify(data), status


@hemis_user_bp.route("/get-speciality", methods=["GET"])
@auth_middleware
def get_speciality():
    department_id = request.args.get("department_id")
    if not department_id:
        return jsonify({"error": "Missing department_id"}), 400

    base_url, headers = _hemis_config()
    if not base_url:
        return _missing_hemis_config()

    page = 1
    url = (
        f"{base_url}/department-list?page={page}&active=1"
        f"&_structure_type=12&parent={department_id}"
    )
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return jsonify(
            {"error": "Failed to fetch faculties", "status_code": response.status_code}
        ), response.status_code

    response_data = response.json()

    if "data" not in response_data or "items" not in response_data["data"]:
        return jsonify({"error": "Unexpected response format"}), 500

    page_size = response_data["data"]["pagination"]["pageCount"]
    data = [
        {"id": speciality["id"], "name": speciality["name"]}
        for speciality in response_data["data"]["items"]
        if "(nofaol)" not in speciality["name"]
    ]

    for _ in range(page_size - 1):
        page += 1
        url = (
            f"{base_url}/department-list?page={page}&active=1"
            f"&_structure_type=12&parent={department_id}"
        )
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            return jsonify(
                {
                    "error": "Failed to fetch faculties",
                    "status_code": response.status_code,
                }
            ), response.status_code
        response_data = response.json()
        if "data" not in response_data or "items" not in response_data["data"]:
            return jsonify({"error": "Unexpected response format"}), 500

        for speciality in response_data["data"]["items"]:
            if "(nofaol)" not in speciality["name"]:
                data.append({"id": speciality["id"], "name": speciality["name"]})

    return jsonify(data)


@hemis_user_bp.route("/get-users", methods=["GET"])
@auth_middleware
def get_users():
    department_id = request.args.get("department_id")
    if not department_id:
        return jsonify({"error": "Missing department_id"}), 400

    base_url, headers = _hemis_config()
    if not base_url:
        return _missing_hemis_config()

    page = 1
    url = f"{base_url}/employee-list?type=all&page={page}&_department={department_id}"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return jsonify(
            {"error": "Failed to fetch faculties", "status_code": response.status_code}
        ), response.status_code

    response_data = response.json()

    if "data" not in response_data or "items" not in response_data["data"]:
        return jsonify({"error": "Unexpected response format"}), 500

    page_size = response_data["data"]["pagination"]["pageCount"]
    data = [
        {"id": users["employee_id_number"], "name": users["full_name"]}
        for users in response_data["data"]["items"]
    ]

    for _ in range(page_size - 1):
        page += 1
        url = (
            f"{base_url}/employee-list?type=all&page={page}&_department={department_id}"
        )
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            return jsonify(
                {
                    "error": "Failed to fetch faculties",
                    "status_code": response.status_code,
                }
            ), response.status_code
        response_data = response.json()
        if "data" not in response_data or "items" not in response_data["data"]:
            return jsonify({"error": "Unexpected response format"}), 500

        for users in response_data["data"]["items"]:
            data.append({"id": users["employee_id_number"], "name": users["full_name"]})

    return jsonify(data)


@hemis_user_bp.route("/get-all-sector", methods=["GET"])
@auth_middleware
def get_all_sectors():
    base_url, headers = _hemis_config()
    if not base_url:
        return _missing_hemis_config()

    url = f"{base_url}/department-list?limit=200"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return jsonify(
            {"error": "Failed to fetch faculties", "status_code": response.status_code}
        ), response.status_code

    response_data = response.json()

    if "data" not in response_data or "items" not in response_data["data"]:
        return jsonify({"error": "Unexpected response format"}), 500

    data = [
        {"id": sector["id"], "name": sector["name"]}
        for sector in response_data["data"]["items"]
        if "(nofaol)" not in sector["name"]
    ]

    return jsonify(data)
