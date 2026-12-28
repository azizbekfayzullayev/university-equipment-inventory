import os

import requests
from dotenv import load_dotenv

from middleware import auth_middleware

load_dotenv()


def _hemis_headers():
    token = os.getenv("API_TOKEN")
    return {"Authorization": f"Bearer {token}"} if token else {}


def _hemis_base_url():
    return (os.getenv("HEMIS_URL") or "").rstrip("/")


@auth_middleware
def getHemis_user(jshir, pass_number):
    # Example with fake placeholders only:
    # getHemis_user("00000000000000", "AA0000000")
    base_url = _hemis_base_url()
    if not base_url:
        return "HEMIS_URL is not configured.", 503

    url = (
        f"{base_url}/employee-list?type=all"
        f"&passport_pin={jshir}&passport_number={pass_number}"
    )
    response = requests.get(url, headers=_hemis_headers())
    if response.status_code == 200:
        return response.json(), 200
    return "Failed find user!", response.status_code


@auth_middleware
def getFaculty():
    base_url = _hemis_base_url()
    if not base_url:
        return "HEMIS_URL is not configured.", 503

    url = f"{base_url}/department-list?active=1&_structure_type=11"
    response = requests.get(url, headers=_hemis_headers())
    if response.status_code == 200:
        return response.json()
    return "Failed to get Faculties!", response.status_code


def get_user_by_id(user_id):
    base_url = _hemis_base_url()
    if not base_url:
        return "HEMIS_URL is not configured.", 503

    url = f"{base_url}/employee-list?type=all&limit=200&search={user_id}"
    response = requests.get(url, headers=_hemis_headers())
    if response.status_code == 200:
        return response.json()
    return "Failed to get user!", response.status_code
