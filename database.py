import mysql.connector


#Conectar a la base de datos
def conectar():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database = "empresas"
    )

    if conn.is_connected():
        print("Conexión exitosa a la base de datos")
        
    return conn
conectar()

