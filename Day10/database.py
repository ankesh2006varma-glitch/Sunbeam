import mysql.connector

def get_connection():
    con = mysql.connector.connect(
        host="localhost",
        port="3307",
        user="root",
        password="Varma@2006",
        database="smart_agriculture"
    )
    return con