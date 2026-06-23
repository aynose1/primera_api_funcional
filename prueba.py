from database import engine
from config.security import API_KEY_VALIDA

try:
    connection = engine.connect()
    print("Conexión exitosa")
    connection.close()
except Exception as e:
    print(e)

print(API_KEY_VALIDA)