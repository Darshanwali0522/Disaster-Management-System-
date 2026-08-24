import os
from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from db import get_db_connection

load_dotenv()

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/affected', methods=['GET', 'POST'])
def affected_individuals():
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'GET':
        try:
            cursor.execute("SELECT * FROM affected_individuals ORDER BY id DESC")
            individuals = cursor.fetchall()
            return jsonify(individuals)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()
    
    elif request.method == 'POST':
        data = request.get_json(silent=True) or {}
        required = ['name', 'age', 'location', 'needs', 'status']
        if not all(field in data for field in required):
            return jsonify({'error': 'Missing required fields'}), 400
            
        try:
            cursor.execute(
                "INSERT INTO affected_individuals (name, age, location, needs, status) VALUES (%s, %s, %s, %s, %s)",
                (data['name'], int(data['age']), data['location'], data['needs'], data['status'])
            )
            conn.commit()
            return jsonify({'message': 'Affected individual added successfully'}), 201
        except Exception as e:
            conn.rollback()
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()

@app.route('/api/resources', methods=['GET', 'POST'])
def resources():
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'GET':
        try:
            cursor.execute("SELECT * FROM resources ORDER BY id DESC")
            items = cursor.fetchall()
            return jsonify(items)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()
    
    elif request.method == 'POST':
        data = request.get_json(silent=True) or {}
        required = ['type', 'quantity', 'location', 'status']
        if not all(field in data for field in required):
            return jsonify({'error': 'Missing required fields'}), 400
            
        try:
            cursor.execute(
                "INSERT INTO resources (type, quantity, location, status) VALUES (%s, %s, %s, %s)",
                (data['type'], int(data['quantity']), data['location'], data['status'])
            )
            conn.commit()
            return jsonify({'message': 'Resource added successfully'}), 201
        except Exception as e:
            conn.rollback()
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()

@app.route('/api/volunteers', methods=['GET', 'POST'])
def volunteers():
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'GET':
        try:
            cursor.execute("SELECT * FROM volunteers ORDER BY id DESC")
            items = cursor.fetchall()
            return jsonify(items)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()
    
    elif request.method == 'POST':
        data = request.get_json(silent=True) or {}
        required = ['name', 'contact', 'location', 'availability']
        if not all(field in data for field in required):
            return jsonify({'error': 'Missing required fields'}), 400
            
        try:
            cursor.execute(
                "INSERT INTO volunteers (name, contact, location, availability) VALUES (%s, %s, %s, %s)",
                (data['name'], data['contact'], data['location'], data['availability'])
            )
            conn.commit()
            return jsonify({'message': 'Volunteer registered successfully'}), 201
        except Exception as e:
            conn.rollback()
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()

@app.route('/api/aid', methods=['GET', 'POST'])
def aid_distributions():
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'GET':
        try:
            cursor.execute("SELECT * FROM aid_distributions ORDER BY date DESC, id DESC")
            items = cursor.fetchall()
            return jsonify(items)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()
    
    elif request.method == 'POST':
        data = request.get_json(silent=True) or {}
        required = ['resource_type', 'quantity', 'distributed_to', 'date']
        if not all(field in data for field in required):
            return jsonify({'error': 'Missing required fields'}), 400
            
        try:
            cursor.execute(
                "INSERT INTO aid_distributions (resource_type, quantity, distributed_to, date) VALUES (%s, %s, %s, %s)",
                (data['resource_type'], int(data['quantity']), data['distributed_to'], data['date'])
            )
            conn.commit()
            return jsonify({'message': 'Aid distribution recorded successfully'}), 201
        except Exception as e:
            conn.rollback()
            return jsonify({'error': str(e)}), 500
        finally:
            cursor.close()
            conn.close()

@app.route('/api/dashboard', methods=['GET'])
def dashboard():
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT COUNT(*) as count FROM affected_individuals")
        res_affected = cursor.fetchone()
        affected_count = res_affected['count'] if res_affected else 0
        
        cursor.execute("SELECT SUM(quantity) as total FROM resources WHERE status = 'Available'")
        res_resources = cursor.fetchone()
        resources_total = (res_resources['total'] if res_resources and res_resources['total'] is not None else 0)
        
        cursor.execute("SELECT COUNT(*) as count FROM volunteers")
        res_volunteers = cursor.fetchone()
        volunteers_count = res_volunteers['count'] if res_volunteers else 0
        
        cursor.execute("SELECT SUM(quantity) as total FROM aid_distributions")
        res_aid = cursor.fetchone()
        aid_total = (res_aid['total'] if res_aid and res_aid['total'] is not None else 0)
        
        return jsonify({
            'total_affected': affected_count,
            'total_resources': resources_total,
            'total_volunteers': volunteers_count,
            'total_aid_distributed': aid_total
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/reports', methods=['GET'])
def reports():
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT COUNT(*) as affected_count FROM affected_individuals")
        affected_count = (cursor.fetchone() or {}).get('affected_count', 0)
        
        cursor.execute("SELECT SUM(quantity) as resources_total FROM resources WHERE status = 'Available'")
        res_res = cursor.fetchone() or {}
        resources_total = res_res.get('resources_total') or 0
        
        cursor.execute("SELECT COUNT(*) as volunteers_count FROM volunteers")
        volunteers_count = (cursor.fetchone() or {}).get('volunteers_count', 0)
        
        cursor.execute("SELECT SUM(quantity) as aid_total FROM aid_distributions")
        res_aid = cursor.fetchone() or {}
        aid_total = res_aid.get('aid_total') or 0
        
        cursor.execute("SELECT * FROM aid_distributions ORDER BY date DESC LIMIT 5")
        recent_aid = cursor.fetchall()
        
        return jsonify({
            'summary': {
                'affected_count': affected_count,
                'resources_total': resources_total,
                'volunteers_count': volunteers_count,
                'aid_total': aid_total
            },
            'recent_aid': recent_aid
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)