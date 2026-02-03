from flask import Blueprint, request, jsonify, url_for
from middleware import auth_middleware
from db.db import execute_query
# from flask_paginate import Pagination, get_page_args


texnika_bp = Blueprint('texnika', __name__)

@texnika_bp.route('/api/texnika', defaults={'id': None}, methods=['GET'])
@texnika_bp.route('/api/texnika/<int:id>', methods=['GET'])
def get_texnika(id=None):
    page = request.args.get('page', 1, type=int)
    
    if id is not None:
        try:
            query = "SELECT * FROM texnika WHERE id = ?"
            rows = execute_query(query, (id,))
            if not rows:
                return jsonify({"message": "Record not found"})
            data = [{'id': row[0], 'name': row[1]} for row in rows]
            return jsonify({"data": data})  # No pagination needed for a single record
        except Exception as e:
            return jsonify({"message": str(e)})

    # Pagination setup
    per_page = 5
    start = (page - 1) * per_page  # ✅ Correct 

    try:
        # Get total record count
        query_count = "SELECT COUNT(*) FROM texnika"
        total_records = execute_query(query_count)[0][0]  # ✅ Correct total count

        # Get paginated records
        query = "SELECT * FROM texnika LIMIT ? OFFSET ?"
        rows = execute_query(query, (per_page, start))  # ✅ Correct LIMIT and OFFSET

        data = [{'id': row[0], 'name': row[1]} for row in rows]

        next_page = url_for('texnika.get_texnika', page=page + 1, per_page=per_page, _external=True).replace("http://", "https://") if (start + per_page) < total_records else None
        prev_page = url_for('texnika.get_texnika', page=page - 1, per_page=per_page, _external=True).replace("http://", "https://") if page > 1 else None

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
        return jsonify({"message": str(e)})


@texnika_bp.route('/api/texnika-all', defaults={'id': None}, methods=['GET'])
@texnika_bp.route('/api/texnika-all/<int:id>', methods=['GET'])
def get_all_texnika(id=None):
    
    if id is not None:
        query = "SELECT * FROM texnika WHERE id = ?"
        params = query, (id,)
    else:
        query = "SELECT * FROM texnika"
        params = query
    
    print(params)
    try:
        rows = execute_query(params)
    except Exception as e:
        return jsonify({"message": e})

    if not rows:
        return jsonify({"message": "Record not found"})
    
    data = [{'id': row[0], 'name': row[1]} for row in rows]

    return jsonify({"data": data})  # No pagination needed for a single record


@texnika_bp.route('/api/texnika', methods=['POST'])
@auth_middleware
def add_texnika():
    data = request.get_json()

    query = "INSERT INTO texnika (nomi) VALUES (?)"
    try:
        print("kirdi")
        result = execute_query(query, (data['nomi'],))
    except Exception as e:
        return jsonify({"message" : e}), 404
    
    return jsonify({'message': 'Record added successfully'}), 201


@texnika_bp.route('/api/texnika/<int:id>', methods=['PUT'])
@auth_middleware
def update_texnika(id):
    data = request.get_json()
    print(data)
    nomi = data['nomi']
    update_query = """
    UPDATE texnika
    SET nomi = ?
    WHERE id = ?
    """

    try:
        result = execute_query(update_query, (nomi, id))
    except Exception as e:
        return jsonify({"message" : e}), 404

    return jsonify({"message": "Record updated successfully"}), 200


@texnika_bp.route('/api/texnika/<int:id>', methods=['DELETE'])
@auth_middleware
def delete_texnika(id):
    query = "DELETE FROM texnika WHERE id = ?"

    try:
        result = execute_query(query, (id,))
    except Exception as e:
        return jsonify({"message" : e}), 404
    
    return jsonify({"message": "Record deleted successfully"}), 200
