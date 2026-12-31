
from flask import Flask, request
from database import execute_query, execute_select_query

# Create Flask server
srv = Flask(__name__)

@srv.get('/')
def homepage():
    return "Soil Moisture Sensor Readings!"

# CREATE -- POST
@srv.post('/adddevice')
def add_device():
    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')
    date_time = request.form.get('date_time')
    query = f"""
        INSERT INTO soil_moisture(sensor_id, moisture_level)
        VALUES ('{sensor_id}', '{moisture_level}', '{date_time}');
    """
    execute_query(query)
    return f"New sensor with id {sensor_id} is added successfully!"

# RETRIEVE -- GET
@srv.get('/getdevices')
def get_devices():
    query = "SELECT * FROM soil_moisture;"
    readings = execute_select_query(query)
    return f"Readings: {readings}"

# UPDATE -- PUT
@srv.put('/updatedevice')
def update_device():
    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')
    query = f"""
        UPDATE soil_moisture
        SET moisture_level = '{moisture_level}'
        WHERE sensor_id = '{sensor_id}';
    """
    execute_query(query)
    return f"Moisture level of sensor {sensor_id} updated successfully!"

# DELETE -- DELETE
@srv.delete('/deletedevice')
def delete_device():
    sensor_id = request.form.get('sensor_id')
    query = f"""
        DELETE FROM soil_moisture
        WHERE sensor_id = '{sensor_id}';
    """
    execute_query(query)
    return f"Sensor readings of id {sensor_id} deleted successfully!"

# RETRIEVE READINGS BELOW THRESHOLD -- GET
@srv.get('/belowthreshold')
def get_readings_below_threshold():
    threshold = request.args.get('threshold')
    query = f"""
        SELECT * FROM soil_moisture
        WHERE moisture_level < {threshold};
    """
    readings = execute_select_query(query)
    return f"Sensor readings below moisture threshold {threshold}: {readings}"

# Run server continuously
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)
