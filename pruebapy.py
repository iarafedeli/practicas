import psycopg2
try:
    # Intentamos conectar a mano forzando UTF-8
    conn = psycopg2.connect("postgresql://admin:admin123@localhost:5432/questions_db", client_encoding="utf8")
    print("¡Conexión exitosa a la base de datos!")
    conn.close()
except Exception as e:
    print("El verdadero error oculto es:")
    print(e)