from flask import Blueprint, request, jsonify
from middleware import auth_middleware
from db.db import execute_query

yuk_turi_bp = Blueprint('yuk_turi', __name__)

@yuk_turi_bp.route('/api/yuk_turi', methods=['GET'])
@auth_middleware
def get_yuk_turi():
    """Fetch paginated yuk_turi records."""
    page = request.args.get('page', 1, type=int)
    per_page = 5  # Change this as needed

    offset = (page - 1) * per_page

    query = """
        SELECT 
            y.id AS id, 
            y.nomi AS nomi, 
            t.nomi AS category  
        FROM yuk_turi y
        LEFT JOIN texnika t ON t.id = y.texnika_id
        LIMIT ? OFFSET ?
    """
    params = (per_page, offset)

    count_query = "SELECT COUNT(*) FROM yuk_turi"
    total_count = execute_query(count_query, ())[0][0]  # Get total count

    try:
        rows = execute_query(query, params)
        total_pages = (total_count + per_page - 1) // per_page  # Calculate total pages

        return jsonify({
            "data": [{'id': row[0], 'name': row[1], 'category': row[2]} for row in rows],
            "pagination": {
                "current_page": page,
                "prev_page": f"/api/yuk_turi?page={page - 1}" if page > 1 else None,
                "next_page": f"/api/yuk_turi?page={page + 1}" if page < total_pages else None,
                "total_pages": total_pages
            }
        })
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@yuk_turi_bp.route('/api/yuk-turi-all', defaults={'id': None}, methods=['GET'])
@yuk_turi_bp.route('/api/yuk-turi-all/<int:id>', methods=['GET'])
def get_all_yuk_turi(id=None):
    if id is not None:
        query = """SELECT 
            y.id AS id, 
            y.nomi AS nomi, 
            t.nomi AS category  
            FROM yuk_turi y
            LEFT JOIN texnika t ON t.id = y.texnika_id 
            WHERE y.id = ?"""
        params = (id,)
    else:
        query = """SELECT 
            y.id AS id, 
            y.nomi AS nomi, 
            t.nomi AS category  
            FROM yuk_turi y
            LEFT JOIN texnika t ON t.id = y.texnika_id"""
        params = ()

    try:
        rows = execute_query(query, params)
    except Exception as e:
        return jsonify({"message": str(e)}), 500

    # if not rows:
    #     return jsonify({"message": "Record not found"}), 404
    
    data = [{'id': row[0], 'name': row[1], 'category': row[2]} for row in rows]
    return jsonify({"data": data})


@yuk_turi_bp.route('/api/yuk_turi', methods=['POST'])
@auth_middleware
def add_yuk_turi():
    data = request.get_json()
    print(data)
    query = "INSERT INTO yuk_turi (nomi, texnika_id) VALUES (?, ?)"
    try:
        result = execute_query(query , (data['nomi'], data['texnika_id'],))
    except Exception as e:
        return jsonify({"message" : e}), 404

    return jsonify({'message': 'Record added successfully'}), 201


@yuk_turi_bp.route('/api/yuk_turi/<int:id>', methods=['PUT'])
@auth_middleware
def update_yuk_turi(id):
    data = request.get_json()
    update_query = """
    UPDATE yuk_turi
    SET nomi = ?,
    texnika_id = ?
    WHERE id = ?
    """

    try:
        result = execute_query(update_query, (data['name'], int(data['category_id']), id))
    except Exception as e:
        return jsonify({"message" : e}), 404
    
    # Return a success message
    return jsonify({"message": "Record updated successfully"}), 200



@yuk_turi_bp.route('/api/yuk_turi/<int:id>', methods=['DELETE'])
@auth_middleware
def delete_yuk_turi(id):
    query = "DELETE FROM yuk_turi WHERE id = ?"
    try:
        result = execute_query(query, (id,))
    except Exception as e:
        return jsonify({"message" : e}), 404

    
    return jsonify({"message": "Record deleted successfully"}), 200
