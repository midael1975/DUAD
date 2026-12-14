from database import engine

try:
    with engine.connect() as connection:
        print("Conexión exitosa con PostgreSQL")

except Exception as error:
    print("Error de conexión:")
    print(error)