from flask import Blueprint, request, jsonify, url_for
from middleware import auth_middleware
from db.db import execute_query

main_devices_types_bp = Blueprint('main_devices_types', __name__)

@main_devices_types_bp.route('/api/main-devices-types-paginated', methods=['GET'])
def get_main_devices_type_paginated():
    page = request.args.get('page', 1, type=int)
    per_page = 5
    start = (page - 1) * per_page
    try:
        query_count = "SELECT COUNT(*) FROM main_devices_types"
        total_records = execute_query(query_count)[0][0]
        query = "SELECT * FROM main_devices_types LIMIT ? OFFSET ?"
        rows = execute_query(query, (per_page, start))
        data = [{'id': row[0], 'name': row[1], 'main_device_id': row[2]} for row in rows]
        next_page = url_for('main_devices_types.get_main_devices_types', page=page + 1, _external=True).replace("http://", "https://") if (start + per_page) < total_records else None
        prev_page = url_for('main_devices_types.get_main_devices_types', page=page - 1, _external=True).replace("http://", "https://") if page > 1 else None
        return jsonify({
            "data": data,
            "pagination": {
                "current_page": page,
                "per_page": per_page,
                "total_records": total_records,
                "next_page": next_page,
                "prev_page": prev_page
            }
        })
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@main_devices_types_bp.route('/api/main-devices-types/all', methods=['GET'])
def get_all_main_devices_types():
    try:
        query = "SELECT * FROM main_devices_types"
        rows = execute_query(query)
        data = [{'id': row[0], 'name': row[1], 'main_device_id': row[2]} for row in rows]
        return jsonify({"data": data})
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@main_devices_types_bp.route('/api/main-devices-types/<int:id>', methods=['GET'])
def get_main_device_type_by_id(id):
    try:
        query = "SELECT * FROM main_devices_types WHERE id = ?"
        rows = execute_query(query, (id,))
        data = {
            {'id': row[0], 
            'name': row[1], 
            'main_device_id': row[2] }
            for row in rows
            }
        if not rows:
            return jsonify({"message": "Record not found"}), 404
        # data = {'id': rows[0][0], 'name': rows[0][1], 'main_device_id': rows[0][2]}
        return jsonify({"data": data})
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@main_devices_types_bp.route('/api/main-devices-types', methods=['POST'])
@auth_middleware
def add_main_device_type():
    data = request.get_json()
    try:
        query = "INSERT INTO main_devices_types (name, main_device_id) VALUES (?, ?)"
        execute_query(query, (data['name'], data['main_device_id']))
        return jsonify({'message': 'Record added successfully'}), 201
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@main_devices_types_bp.route('/api/main-devices-types/<int:id>', methods=['PUT'])
@auth_middleware
def update_main_device_type(id):
    data = request.get_json()
    try:
        query = "UPDATE main_devices_types SET name = ?, main_device_id = ? WHERE id = ?"
        execute_query(query, (data['name'], data['main_device_id'], id))
        return jsonify({'message': 'Record updated successfully'}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500


@main_devices_types_bp.route('/api/main-devices-types/<int:id>', methods=['DELETE'])
@auth_middleware
def delete_main_device_type(id):
    try:
        query = "DELETE FROM main_devices_types WHERE id = ?"
        execute_query(query, (id,))
        return jsonify({'message': 'Record deleted successfully'}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500