from flask import Blueprint, request, jsonify, url_for
from datetime import datetime
from middleware import auth_middleware
from db.db import execute_query


main_yuk_bp = Blueprint('main_yuk', __name__)


@main_yuk_bp.route('/api/main_yuk', methods=['GET'])
@auth_middleware
def get_main_yuk():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 5, type=int)
    start = (page - 1) * per_page

    query_base = """
        SELECT 
            m.name AS name,
            m.firma AS firma,
            y.nomi AS yuk_turi,
            p.nomi AS parametr,
            m.measurement AS measurement,
            m.qoldi_aggregate AS qoldi,
            m.berilgan_sana AS sana,
            m.hemis_id,
            m.id
        FROM main_yuk m
        LEFT JOIN yuk_turi y ON y.id = m.yuk_turi_id
        LEFT JOIN parametr p ON p.id = m.parametr_id
    """

    try:
        # Get total record count
        query_count = "SELECT COUNT(*) FROM main_yuk"
        total_records = execute_query(query_count)[0][0]

        # Get paginated records
        paginated_query = f"{query_base} LIMIT ? OFFSET ?"
        rows = execute_query(paginated_query, (per_page, start))

        data = []
        for row in rows:
            sana = (
                datetime.strptime(row[6], "%Y-%m-%d %H:%M:%S").strftime("%Y-%m-%d")
                if row[6] else None
            )
            data.append({
                'name': row[0], 'firma': row[1], 'yuk_turi': row[2],
                'parametr': row[3], 'measurement': row[4], 'qoldi': row[5],
                'sana': sana, 'hemis_id': row[7], 'id': row[8]
            })

        next_page = url_for('main_yuk.get_main_yuk', page=page + 1, per_page=per_page, _external=True).replace("http://", "https://") if (start + per_page) < total_records else None
        prev_page = url_for('main_yuk.get_main_yuk', page=page - 1, per_page=per_page, _external=True).replace("http://", "https://") if page > 1 else None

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


@main_yuk_bp.route('/api/main_yuk_all', defaults={'id': None}, methods=['GET'])
@main_yuk_bp.route('/api/main_yuk_all/<int:id>', methods=['GET'])
@auth_middleware
def get_main_yuk_all(id=None):
    
    
    query_base = """
                    select 
                    m.name as name,
                    m.firma as firma,
                    y.nomi as yuk_turi,
                    p.nomi as parametr,
                    m.measurement AS measurement,
                    m.qoldi_aggregate as qoldi,
                    m.berilgan_sana as sana,
                    m.hemis_id,
                    m.id
                    from main_yuk m
                    left join yuk_turi y
                    on y.id = m.yuk_turi_id
                    left join parametr p
                    on p.id = m.parametr_id
            """
    try:
        if id is None:
            query = query_base
            rows = execute_query(query)
        else:
            query = f"""
                    {query_base}
                    where m.id = ?
            """
            print(query)
            rows = execute_query(query, (id,))
    except Exception as e:
        return jsonify({"message": e}), 404

    data = []
    for row in rows:
        try:
            # ✅ Convert only if the value is not None
            sana = (
                datetime.strptime(row[6], "%Y-%m-%d %H:%M:%S").strftime("%Y-%m-%d")
            if row[6] else None
            )
        except ValueError:
            sana = None  

        data.append({
            'name': row[0], 'firma': row[1], 'yuk_turi': row[2],
            'parametr': row[3], 'measurement': row[4], 'qoldi': row[5],
            'sana': sana,  
            'hemis_id': row[7], 'id': row[8]
        })

    return jsonify(data)


@main_yuk_bp.route('/api/main_yuk', methods=['POST'])
@auth_middleware
def add_main_yuk():
    data = request.get_json()
    hemis_id, name = map(str.strip, data['name'].split("|"))
    query = """
        INSERT INTO main_yuk (name, hemis_id, yuk_turi_id, parametr_id, measurement, berilgan_sana, qoldi_aggregate, firma)
        VALUES (?, ?, ?, ?, ?, DATETIME('now'), ?, ?)
    """
    try:
        result = execute_query(query, 
                               (name, 
                                int(hemis_id), 
                                data['yuk_turi_id'], 
                                data['parametr_id'], 
                                data['measurement'], 
                                data['measurement'], 
                                data['firma']))
    except Exception as e:
        return jsonify({"message": e}), 404

    # Return a success message
    return jsonify({"message": "Record updated successfully"}), 200



@main_yuk_bp.route('/api/main_yuk/<int:id>', methods=['PUT'])
@auth_middleware
def update_main_yuk(id):
    data = request.get_json()
    print(data)
    # Extract fields from the JSON data
    name = data.get('userName')
    hemis_id = int(data.get('userID'))
    yuk_turi_id = int(data.get('yuk'))
    parametr_id = int(data.get('parametr'))
    measurement = float(data.get('measurement'))
    qoldi_aggregate = data.get('qoldi')
    firma = data.get('firma')
    update_query = """
        UPDATE main_yuk
        SET   name = ?
            , hemis_id = ?
            , yuk_turi_id = ?
            , parametr_id = ?
            , measurement = ?
            , berilgan_sana = datetime('now')
            , qoldi_aggregate = ?
            , firma = ?
        WHERE id = ?
    """
    try:
        result = execute_query(update_query, 
                               (name, hemis_id, yuk_turi_id, parametr_id, measurement,
                                    qoldi_aggregate, firma, id))
    except Exception as e:
        return jsonify({"message": str(e)}), 404

    # Return a success message
    return jsonify({"success": True, "message": "Record updated successfully"}), 200


@main_yuk_bp.route('/api/main_yuk/<int:id>', methods=['DELETE'])
@auth_middleware
def delete_main_yuk(id):
    query = "DELETE FROM main_yuk WHERE id = ?"
    try:
        result = execute_query(query, (id,))
    except Exception as e:
        print(e)
        return jsonify({"message" : e}), 404
    
    return jsonify({"message": "Record deleted successfully"}), 200
