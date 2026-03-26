from flask import Flask, render_template, request, redirect, url_for
from database import conectar


#Crear la app del proyecto
app = Flask(__name__)

#Crear la ruta principal 

@app.route('/')
def inicio():
    return render_template('index.html')
    
#Crear ruta para registrar usuarios
@app.route('/guardar_usuario', methods=['POST'])

def guardar_usuario():
    
    usuario = request.form['usuario']
    password = request.form['password']
    rolusu = request.form['rol']
    documento = request.form['documento']
    
    #Llamar a la conexion
    conn = conectar()
    cursor = conn.cursor()
    
    #Crear sql
    sql = "INSERT INTO usuario (usuario, pasword, rol, docuEmple) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (usuario, password, rolusu, documento))
    conn.commit()
    return "Usuario guardado"

sqldoc = "SELECT docuEmple FROM usuario WHERE docuEmple = %s" 

if __name__ == '__main__':
    app.run(debug=True)
    
    
