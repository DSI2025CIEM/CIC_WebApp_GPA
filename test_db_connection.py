#C:\CIC_WebApp\test_db_connection.py
import os
import pyodbc

SERVER = os.getenv("DB_SERVER", "host.docker.internal,14330")
DATABASE = os.getenv("DB_DATABASE", "ForceSyncDB_Worker")
USERNAME = os.getenv("DB_USERNAME", "sa")
PASSWORD = os.getenv("DB_PASSWORD", "1234")
DRIVER = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")

print(f"🔍 Conectando a {SERVER} / {DATABASE}...")

try:
    conn_str = (
    f"DRIVER={{{DRIVER}}};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    f"UID={USERNAME};"
    f"PWD={PASSWORD};"
    )
    conn = pyodbc.connect(conn_str, timeout=5)
    cursor = conn.cursor()
    cursor.execute("SELECT @@VERSION")
    print("✅ Conexión exitosa:", cursor.fetchone()[0])
    conn.close()
except Exception as e:
    print("❌ Error al conectar:", e)
