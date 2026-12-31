# Create a Flask-based Smart Home Monitoring System:
# Accept sensor data (light status, fan status, temperature) via /update.
# Store values in a database.
# Provide a /status route that shows:
# ON/OFF status of devices
# Current temperature

from flask import Flask, request, jsonify

from database import execute_query, execute_select_query

# Create Flask server
srv = Flask(__name__)

# Homepage
@srv.get('/')
def homepage():
    return "IoT Application - Smart Home Monitoring System"

# Update Sensor Data -- POST
@srv.post('/update')
def update():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Please provide JSON data"}), 400

    light_status = data.get('light_status')
    fan_status = data.get('fan_status')
    temperature = data.get('temperature')

    if not isinstance(light_status, str) or not isinstance(fan_status, str):
        return jsonify({"error": "Invalid light or fan status"}), 400

    light_status = light_status.upper()
    fan_status = fan_status.upper()

    if light_status not in ['ON', 'OFF'] or fan_status not in ['ON', 'OFF']:
        return jsonify({"error": "Device status must be ON or OFF"}), 400

    try:
        temperature = float(temperature)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid temperature"}), 400

    query = f"""INSERT INTO smart_home
        (light_status, fan_status, temperature)
        VALUES (
        '{light_status}',
        '{fan_status}',
        {temperature});"""

    execute_query(query)

    return jsonify({
        "message": "Sensor data updated successfully",
        "light_status": light_status,
        "fan_status": fan_status,
        "temperature": temperature
    })

# Display Current Status -- GET
@srv.get('/status')
def status():

    query = """SELECT light_status, fan_status, temperature
        FROM smart_home
        ORDER BY id DESC
        LIMIT 1;"""

    devices = execute_select_query(query)

    if devices:
        return jsonify({
            "light_status": devices[0][0],
            "fan_status": devices[0][1],
            "temperature": devices[0][2]
        })

    return jsonify({
        "message": "No sensor readings available"
    })

# Run Flask server
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)