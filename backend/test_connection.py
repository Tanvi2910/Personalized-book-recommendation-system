from db_config import create_connection

try:
    connection = create_connection()

    if connection.is_connected():
        print("Database Connected Successfully!")

    connection.close()

except Exception as e:
    print("Connection Failed:", e)
    