import requests
import os
from dotenv import load_dotenv
from middleware import auth_middleware

load_dotenv()

@auth_middleware
def getHemis_user(jshir, pass_number):

    url = f'{os.getenv('HEMIS_URL')}/employee-list?type=all&passport_pin={jshir}&passport_number={pass_number}'  # Change this to your actual endpoint URL
    token = os.getenv('API_TOKEN')  # Replace with your actual Bearer token
    headers = {
        "Authorization": f"Bearer {token}",
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json(), 200
    else:
        return "Failed find user!", response.status_code

# getHemis_user(30310781050019, 'AB3152592')

@auth_middleware
def getFaculty():
    url = f'{os.getenv('HEMIS_URL')}/department-list?active=1&_structure_type=11'  # Change this to your actual endpoint URL
    token = os.getenv('API_TOKEN')  # Replace with your actual Bearer token
    headers = {
        "Authorization": f"Bearer {token}",
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return "Failed to get Faculties!", response.status_code
    
def get_user_by_id(user_id):
    url = f'{os.getenv('HEMIS_URL')}/employee-list?type=all&limit=200&search={user_id}'  # Change this to your actual endpoint URL
    token = os.getenv('API_TOKEN')  # Replace with your actual Bearer token
    headers = {
        "Authorization": f"Bearer {token}",
    }
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        return response.json()
    else:
        return "Failed to get user!", response.status_code
    