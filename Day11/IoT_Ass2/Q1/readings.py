# 1.Create a python flask server to perform CRUD operation on table sensor_readings
# table sensor_readings has fields:
# id
# temperature
# humidity
# timestamp
# also add web service to display all records where value is below a threshold value

# using Flask class from flask module
from flask import Flask, request
from database import execute_query, execute_select_query

# create a server of Flask
srv = Flask(__name__)

@srv.get('/')
def homepage():
    return "Sensor Readings !"

# Create    -- POST
@srv.post('/adddevice')
def add_device():
    id = request.form.get('id')
    temperature = request.form.get('temperature')
    humidity = request.form.get('humidity')
    query = f"insert into                           \
        sensor_readings(id, temperature, humidity)           \
        values(                                     \
        '{id}',                                     \
        '{temperature}',                                   \
        '{humidity}'                                  \
    );"
    execute_query(query)
    return f"New device with id {id} is added successfully !!!"

# Retrieve  -- GET
@srv.get('/getdevices')
def get_devices():
    query = "select * from sensor_readings;"
    reading = execute_select_query(query)
    return f"Readings : {reading}"

# Update -- PUT
@srv.put('/updatedevice')
def update_device():
    id = request.form.get('id')
    temperature = request.form.get('temperature')
    query = f"""
        UPDATE sensor_readings
        SET temperature = '{temperature}'
        WHERE id = '{id}';
    """
    execute_query(query)
    return f"Temperature of sensor with id {id} is updated successfully !!!"

# Delete    -- DELETE
@srv.delete('/deletedevice')
def delete_device():
    id = request.form.get('id')
    query = f"delete from sensor_readings where id = {id};"
    execute_query(query)
    return f"sensor readings of id {id} is deleted successfully !!!"

# Retrieve sensor readings below threshold -- GET
@srv.get('/belowthreshold')
def get_readings_below_threshold():
    threshold = request.args.get('threshold')
    query = f"""
        SELECT * FROM sensor_readings
        WHERE temperature < {threshold};
    """
    readings = execute_select_query(query)
    return f"Sensor readings below temperature {threshold}: {readings}"

# run server continuously
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)