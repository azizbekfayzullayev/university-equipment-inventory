from flask import Blueprint, request, jsonify, url_for
from middleware import auth_middleware
from db.db import execute_query

parametr_bp = Blueprint('parametr', __name__)

@parametr_bp.route('/api/parametr', defaults={'id': None}, methods=['GET'])
@parametr_bp.route('/api/parametr/<int:id>', methods=['GET'])
@auth_middleware
def get_parametr(id=None):
    page = request.args.get('page', 1, type=int)

    if id is not None:
        try:
            query = "SELECT * FROM parametr WHERE id = ?"
            rows = execute_query(query, (id,))
            if not rows:
                return jsonify({"message": "Record not found"})
            data = [{'id': row[0], 'name': row[1]} for row in rows]
            return jsonify({"data": data})  # No pagination needed for a single record
        except Exception as e:
            return jsonify({"message": str(e)})

    # Pagination setup
    per_page = 5
    start = (page - 1) * per_page

    try:
        # Get total record count
        query_count = "SELECT COUNT(*) FROM parametr"
        total_records = execute_query(query_count)[0][0]

        # Get paginated records
        query = "SELECT * FROM parametr LIMIT ? OFFSET ?"
        rows = execute_query(query, (per_page, start))

        data = [{'id': row[0], 'name': row[1]} for row in rows]

        next_page = url_for('parametr.get_parametr', page=page + 1, per_page=per_page, _external=True).replace("http://", "https://") if (start + per_page) < total_records else None
        prev_page = url_for('parametr.get_parametr', page=page - 1, per_page=per_page, _external=True).replace("http://", "https://") if page > 1 else None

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



@parametr_bp.route('/api/parametr-all', defaults={'id': None}, methods=['GET'])
@parametr_bp.route('/api/parametr-all/<int:id>', methods=['GET'])
def get_all_parametr(id=None):
    
    if id is not None:
        query = "SELECT * FROM parametr WHERE id = ?"
        params = query, (id,)
    else:
        query = "SELECT * FROM parametr"
        params = query
    
    try:
        rows = execute_query(params)
    except Exception as e:
        return jsonify({"message": e})

    if not rows:
        return jsonify({"message": "Record not found"})
    
    data = [{'id': row[0], 'name': row[1]} for row in rows]

    return jsonify({"data": data})  # No pagination needed for a single record


@parametr_bp.route('/api/parametr', methods=['POST'])
@auth_middleware
def add_parametr():
    data = request.get_json()
    query = """
    INSERT INTO parametr (nomi)
    VALUES (?)
    """
    try:
        result = execute_query(query, (data['nomi'],))
    except Exception as e:
        return jsonify({"message" : e}), 404

    return jsonify({'message': 'Record added successfully'}), 201


@parametr_bp.route('/api/parametr/<int:id>', methods=['PUT'])
@auth_middleware
def update_parametr(id):
    data = request.get_json()
    update_query = """
    UPDATE parametr
    SET nomi = ?
    WHERE id = ?
    """

    try:
        result = execute_query(update_query, (data['nomi'], id))
    except Exception as e:
        return jsonify({"message" : e}), 404

    return jsonify({"message": "Record updated successfully"}), 200


@parametr_bp.route('/api/parametr/<int:id>', methods=['DELETE'])
@auth_middleware
def delete_parametr(id):
    query = "DELETE FROM parametr WHERE id = ?"
    try:
        result = execute_query(query, (id,))
    except Exception as e:
        return jsonify({"message" : e}), 404
    
    return jsonify({"message": "Record deleted successfully"}), 200
