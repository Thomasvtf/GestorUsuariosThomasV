from flask import Flask, render_template, url_for, request, flash, redirect, session
from database import conectar

#Crear app del proyecto 
apps = Flask(__name__)
apps.secret_key = "987654321"

#Crear ruta de ingresar y mostrar el formulario
@apps.route('/')
def login():
    return render_template("login.html")

#Proceesar formulario
@apps.route('/login', methods = ['POST'])
def login_form():
    #Crear variables de python user, contraseña para recibir del formulario
    user = request.form['usuario']
    password = request.form['password']
    
    #Llamar a la base de datos
    con = conectar()
    cursor = con.cursor()
    
    sql = "SELECT * FROM usuario WHERE usuario = %s AND pasword = %s"
    cursor.execute(sql,(user, password))
    
    #Resultado de la contraseña
    user = cursor.fetchone()
    
    if user:
        session['usuario'] = user[1]
        session['rol'] = user [3]

        rol = user[3] #Columna rol 
        
        if rol == rol:
            if rol == "administrador":
                return render_template("index.html")
            else:
                return "Bienvenido empleado"
        else:
            return "Rol incorrecto"
    else:
        flash("Usuario o contraseña incorrecto", "danger")
        return redirect(url_for('login_form'))
    
    

#Validar sesion en la pagina inicial    
@apps.route('/inicio')
def inicio():
    if  'usuario' not in session:
        return redirect(url_for('login'))
    else:
        render_template('index.html')
        
#Cerrar sesión
@apps.route('/salir')
def salir():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    apps.run(debug=True)