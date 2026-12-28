from database import get_connection


# CREATE
def insert_data():
    sensor_id = int(input("Enter Sensor ID : "))
    moisture = float(input("Enter Moisture Level : "))

    con = get_connection()
    cursor = con.cursor()

    query = "INSERT INTO soil_moisture VALUES (%s, %s, NOW())"
    cursor.execute(query, (sensor_id, moisture))

    con.commit()
    print("Record Inserted Successfully")

    cursor.close()
    con.close()


# READ
def display_data():
    con = get_connection()
    cursor = con.cursor()

    cursor.execute("SELECT * FROM soil_moisture")

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    con.close()


# UPDATE
def update_data():
    sensor_id = int(input("Enter Sensor ID : "))
    moisture = float(input("Enter New Moisture Level : "))

    con = get_connection()
    cursor = con.cursor()

    query = """
    UPDATE soil_moisture
    SET moisture_level = %s
    WHERE sensor_id = %s
    """

    cursor.execute(query, (moisture, sensor_id))

    print("Rows Updated :", cursor.rowcount)

    con.commit()

    print("Record Updated Successfully")

    cursor.close()
    con.close()

# DELETE
def delete_data():
    sensor_id = int(input("Enter Sensor ID : "))

    con = get_connection()
    cursor = con.cursor()

    query = "DELETE FROM soil_moisture WHERE sensor_id = %s"

    cursor.execute(query, (sensor_id,))
    con.commit()

    print("Record Deleted Successfully")

    cursor.close()
    con.close()


# LOW MOISTURE READINGS
def low_moisture():
    threshold = float(input("Enter Threshold Value : "))

    con = get_connection()
    cursor = con.cursor()

    query = "SELECT * FROM soil_moisture WHERE moisture_level < %s"

    cursor.execute(query, (threshold,))

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    con.close()