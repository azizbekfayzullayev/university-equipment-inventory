from flask import Blueprint, request, jsonify
import json
import requests
import hemis_calls
from middleware import auth_middleware
from dotenv import load_dotenv
import os

load_dotenv()

hemis_user_bp = Blueprint('hemis_user', __name__)

@hemis_user_bp.route('/api/hemis_user', methods=['GET'])
@auth_middleware
def get_hemis_user():
    jshir = request.args.get('jshir')
    pass_number = request.args.get('pass_number')
    data = hemis_calls.getHemis_user(jshir=jshir, pass_number=pass_number)

    return jsonify(data)


@hemis_user_bp.route('/get-speciality', methods=['GET'])
@auth_middleware
def get_speciality():
    department_id = request.args.get('department_id')  # Get parameter from AJAX call
    if not department_id:
        return jsonify({"error": "Missing department_id"}), 400
    
    page = 1
    # https://student.buxdu.uz/rest/v1/data/department-list?page=1&active=1&_structure_type=12
    url = f"{os.getenv('HEMIS_URL')}/department-list?page={page}&active=1&_structure_type=12&parent={department_id}"
    token = os.getenv('API_TOKEN')

    headers = {
        "Authorization": f"Bearer {token}",
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        return jsonify({"error": "Failed to fetch faculties", "status_code": response.status_code}), response.status_code
    
    response_data = response.json()

    if 'data' not in response_data or 'items' not in response_data['data']:
        return jsonify({"error": "Unexpected response format"}), 500


    pageSize = response_data['data']['pagination']['pageCount']
    data = [
        {'id': speciality['id'], 'name': speciality['name']} 
        for speciality in response_data['data']['items']
        if "(nofaol)" not in speciality['name']
    ]
    
    for _ in range(pageSize - 1):
        page+=1
        url = f"{os.getenv('HEMIS_URL')}/department-list?page={page}&active=1&_structure_type=12&parent={department_id}"
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            return jsonify({"error": "Failed to fetch faculties", "status_code": response.status_code}), response.status_code
        response_data = response.json()
        if 'data' not in response_data or 'items' not in response_data['data']:
            return jsonify({"error": "Unexpected response format"}), 500
        
        for speciality in response_data['data']['items']:
            if "(nofaol)" not in speciality['name']:
                data.append(
                    {'id': speciality['id'], 'name': speciality['name']} 
                )
        
    print(data)

    return jsonify(data)  


@hemis_user_bp.route('/get-users', methods=['GET'])
@auth_middleware
def get_users():
    department_id = request.args.get('department_id')  # Get parameter from AJAX call
    if not department_id:
        return jsonify({"error": "Missing department_id"}), 400
    page = 1

    url = f"{os.getenv('HEMIS_URL')}/employee-list?type=all&page={page}&_department={department_id}"
    token = os.getenv('API_TOKEN')


    headers = {
        "Authorization": f"Bearer {token}",
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        return jsonify({"error": "Failed to fetch faculties", "status_code": response.status_code}), response.status_code
    
    response_data = response.json()

    # Ensure the response structure is as expected
    if 'data' not in response_data or 'items' not in response_data['data']:
        return jsonify({"error": "Unexpected response format"}), 500

    pageSize = response_data['data']['pagination']['pageCount']

    data = [
        {'id': users['employee_id_number'], 'name': users['full_name']} 
        for users in response_data['data']['items']
    ]

    for _ in range(pageSize - 1):
        page+=1
        url = f"{os.getenv('HEMIS_URL')}/employee-list?type=all&page={page}&_department={department_id}"
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            return jsonify({"error": "Failed to fetch faculties", "status_code": response.status_code}), response.status_code
        response_data = response.json()
        if 'data' not in response_data or 'items' not in response_data['data']:
            return jsonify({"error": "Unexpected response format"}), 500
        
        for users in response_data['data']['items']:
            data.append(
                {'id': users['employee_id_number'], 'name': users['full_name']} 
            )

    # Extract faculties while filtering out inactive ones
    
    
    print(data)  # Debugging purpose

    return jsonify(data)  # ✅ No json.dumps(), just return JSON directly


@hemis_user_bp.route('/get-all-sector', methods=['GET'])
@auth_middleware
def get_all_sectors():
    # https://student.buxdu.uz/rest/v1/data/department-list?page=1&active=1&_structure_type=12
    url = f"{os.getenv('HEMIS_URL')}/department-list?limit=200"
    token = os.getenv('API_TOKEN')

    headers = {
        "Authorization": f"Bearer {token}",
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        return jsonify({"error": "Failed to fetch faculties", "status_code": response.status_code}), response.status_code
    
    response_data = response.json()

    if 'data' not in response_data or 'items' not in response_data['data']:
        return jsonify({"error": "Unexpected response format"}), 500


    data = [
        {'id': sector['id'], 'name': sector['name']} 
        for sector in response_data['data']['items']
        if "(nofaol)" not in sector['name']
    ]
    
    print(data)

    return jsonify(data)  
