from flask import Blueprint, request, jsonify, url_for
from middleware import auth_middleware
from db.db import execute_query
import json
from datetime import datetime
from hemis_calls import get_user_by_id

yuk_berilgan_bp = Blueprint('yuk_berilgan', __name__)


@yuk_berilgan_bp.route('/api/yuk_berilgan', methods=['GET'])
@auth_middleware
def get_yuk_berilgan():
    page = request.args.get('page', 1, type=int)
    per_page = 5  
    start = (page - 1) * per_page

    try:
        # Get total count for pagination
        query_count = "SELECT COUNT(*) FROM yuk_berilgan"
        total_records = execute_query(query_count)[0][0]

        # Get paginated data
        query = "SELECT * FROM yuk_berilgan ORDER BY id DESC LIMIT ? OFFSET ?"
        rows = execute_query(query, (per_page, start))

        data = [{
            'id': row[0],
            'name': row[1],
            'name_kimga': row[2],
            'hemis_id': row[3],
            'measurement_berdi': row[4],
            'deparmentJSON': json.loads(row[5]),
            'akt_ustanovlen': row[6],
            'inventar_number': row[7],
            'main_yuk_id': row[8],
            'sana': datetime.strptime(row[9], "%Y-%m-%d %H:%M:%S").strftime("%Y-%m-%d") if row[9] else None,
            'sector': row[10]
        } for row in rows]

        # Pagination URLs
        next_page = url_for('yuk_berilgan.get_yuk_berilgan', page=page + 1, per_page=per_page, _external=True).replace("http://", "https://") if (start + per_page) < total_records else None
        prev_page = url_for('yuk_berilgan.get_yuk_berilgan', page=page - 1, per_page=per_page, _external=True).replace("http://", "https://") if page > 1 else None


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


@yuk_berilgan_bp.route('/api/yuk_berilgan_all', defaults={'id': None} , methods=['GET'])
@yuk_berilgan_bp.route('/api/yuk_berilgan_all/<int:id>', methods=['GET'])
@auth_middleware
def get_yuk_berilgan_all(id=None):
    query = "SELECT * FROM yuk_berilgan" if id is None else "SELECT * FROM yuk_berilgan WHERE hemis_id = ?"
    try:
        rows = execute_query(query, (id,) if id else None)
    except Exception as e:
        return jsonify({"message" : e}), 404
    

    return jsonify([{
            'id': row[0],
            'name': row[1],
            'name_kimga': row[2],
            'hemis_id': row[3],
            'measurement_berdi': row[4],
            'deparmentJSON': json.loads(row[5]),
            'akt_ustanovlen': row[6],
            'inventar_number': row[7],
            'main_yuk_id': row[8],
            'sana': datetime.strptime(row[9], "%Y-%m-%d %H:%M:%S").strftime("%Y-%m-%d"),
            'sector': row[10]
        } for row in rows])


# Add a new record to yuk_berilgan

@yuk_berilgan_bp.route('/api/yuk_berilgan', methods=['POST'])
@auth_middleware
def add_yuk_berilgan():
    data = request.get_json()
    print(data)
    query = """
    INSERT INTO yuk_berilgan (name
                            , name_kimga
                            , hemis_id
                            , measurement_berdi
                            , deparmentJSON
                            , akt_ustanovlen
                            , inventar_number
                            , main_yuk_id
                            , sector)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    query1 = """
        UPDATE main_yuk
        SET qoldi_aggregate = ?
        WHERE id = ?
    """

    # Example payload uses fictional demo values only:
    # {
    #   "main_yuk_id": "1",
    #   "main_user_name": "Demo User",
    #   "yuk_user_id": "1002",
    #   "measurement_1": "10.0",
    #   "measurement_2": "1.0",
    #   "inventar": "INV-0001",
    #   "firma": "Sample Co",
    #   "yuk_turi": "Cable",
    #   "parametr": "4GB",
    #   "sector": "Demo"
    # }

    m1, m2 = float(data["measurement_1"]), float(data["measurement_2"])
    if m1 < m2:
        return jsonify({"message" : "Buncha qiymat mavjud emas"}), 404
    
    qoldiq =  m1 - m2

    details = {
        "firma" : data["firma"],
        "parametr" : data["parametr"],
        "yuk_turi" : data["yuk_turi"],
    }

    yuk_user_name = get_user_by_id(data['yuk_user_id'])['data']['items'][0]['full_name']
    print("name:", yuk_user_name)

    try:
        rows = execute_query(query
                   , (data['main_user_name']
                   , yuk_user_name
                   , int(data['yuk_user_id'])
                   , data['measurement_2']
                   , json.dumps(details)
                   , 0
                   , data['inventar']
                   , int(data['main_yuk_id'])
                   , data['sector']))
        rows1 = execute_query(query1, (qoldiq, int(data['main_yuk_id'])))
    except Exception as e:
        return jsonify({"message" : e}), 404

    return jsonify({'message': 'Record added successfully'}), 201

# need to fix this
@yuk_berilgan_bp.route('/api/yuk_berilgan/<int:id>', methods=['PUT'])
@auth_middleware
def update_yuk_berilgan(id):
    data = request.get_json()
    # Extract fields from the JSON data
    name = data.get('name')
    main_person_id = data.get('main_person_id')
    name_kimga = data.get('name_kimga')
    hemis_id = data.get('hemis_id')
    measurement_berdi = data.get('measurement_berdi')
    deparmentJSON = data.get('deparmentJSON')
    akt_ustanovlen = data.get('akt_ustanovlen')
    inventar_number = data.get('inventar_number')
    
    # SQL query to update the record
    update_query = """
        UPDATE yuk_berilgan
        SET name = ?
        , main_person_id = ?
        , name_kimga = ?
        , hemis_id = ?
        , measurement_berdi = ?
        , deparmentJSON = ?
        , akt_ustanovlen = ?
        , inventar_number = ?
        WHERE id = ?
    """
    try:
        rows = execute_query(update_query, (name
                                  , main_person_id
                                  , name_kimga
                                  , hemis_id
                                  , measurement_berdi
                                  , json.dumps(deparmentJSON)
                                  , akt_ustanovlen
                                  , inventar_number
                                  , id))
    except Exception as e:
        return jsonify({"message" : e}), 404
    
    return jsonify({"message": "Record updated successfully"}), 200


@yuk_berilgan_bp.route('/api/yuk_berilgan/<int:id>', methods=['DELETE'])
@auth_middleware
def delete_yuk_berilgan(id):
    query = "DELETE FROM yuk_berilgan WHERE id = ?"
    
    try:
        rows = execute_query(query, (id,))
    except Exception as e:
        return jsonify({"message" : e}), 404
    
    return jsonify({"message": "Record deleted successfully"}), 200


