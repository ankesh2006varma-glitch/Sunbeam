
import mysql.connector

def get_connection():
    con = mysql.connector.connect(
        host="localhost",
        port="3307",
        user="root",
        password="Varma@2006",
        database="smart_home_monitoring"
    )
    return con

def execute_select_query(query):
    # create a connection with mysql server
    connection = get_connection()

    # create a cursor to execute a query
    cursor = connection.cursor()

    # excute a query using cursor
    cursor.execute(query)

    # get data from cursor
    data = cursor.fetchall()

    # close the cursor
    cursor.close()

    # close the connection 
    connection.close()

    # return fetched data
    return data

def execute_query(query):
    # create a connection with mysql server
    connection = get_connection()

    # create a cursor to execute a query
    cursor = connection.cursor()

    # excute a query using cursor
    cursor.execute(query)

    # commit your changes into database server
    connection.commit()

    # close the cursor
    cursor.close()

    # close the connection 
    connection.close()