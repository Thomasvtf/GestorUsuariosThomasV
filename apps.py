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
                return redirect(url_for("inicio"))
            else:
                return redirect(url_for("inicio_empleado"))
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
    
    con = conectar()
    cursor = con.cursor()
    
    cursor.execute("SELECT * FROM usuario")
    usuario = cursor.fetchall()

    cursor.execute("SELECT * FROM empleado")
    empleado = cursor.fetchall()
    
    cursor.execute("SELECT nombreArea FROM departamento")
    departamento = cursor.fetchall()
    
    cursor.close()
    con.close()

    return render_template('index.html', user = usuario, emple = empleado, depa = departamento)
        
#Cerrar sesión
@apps.route('/salir')
def salir():
    session.clear()
    return redirect(url_for('login'))

@apps.route('/eliminar/<int:id>')
def eliminar_usuario(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    con= conectar()
    cursor = con.cursor()
    sql = "SELECT rol FROM usuario WHERE idUsuario = %s"
    cursor.execute(sql, (id,))
    
    usuario = cursor.fetchone()
    
    if usuario:
        rol = usuario[0]
        if rol == "administrador":
            flash("No se puede eliminar el administrador")
        else:
            cursor.execute("DELETE  FROM usuario WHERE idUsuario = %s", (id,))
            con.commit()
            flash("empleado eliminado")
    cursor.close()
    con.close()
    return redirect(url_for('inicio'))

@apps.route('/guardar_usuario', methods=['POST'])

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
    return redirect(url_for('inicio'))
sqldoc = "SELECT docuEmple FROM usuario WHERE docuEmple = %s" 

@apps.route('/registrar_empleado', methods=['POST'])
def registrar_empleado():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    nombres = request.form['nombre']
    apellidos = request.form['apellido']
    departamento = request.form['departamento']  
    doc_emplea = request.form['documento']
    cargo = request.form['cargo']
    horasex = int(request.form['horas'])
    bonificacion = float(request.form['bonificacion'])
    

    def salario_base():
        if cargo.lower() == "gerente":
            return 5000000
        elif cargo.lower() == "administrador":
            return 3500000
        elif cargo.lower() == "contador":
            return 2500000
        else:
            return 1800000
    

    salarioBase = salario_base()
    Hextra = horasex * 3000
    salariobru = salarioBase + Hextra + bonificacion
    salud = salariobru * 0.04
    pension = salariobru * 0.04
    salarioneto = salariobru - salud - pension

    con = conectar()
    cursor = con.cursor()
    sqldepa = "SELECT idArea FROM departamento WHERE nombreArea = %s"
   
    cursor.execute(sqldepa, (departamento,))
    resultado = cursor.fetchone()
    if resultado:
        departamento = resultado[0]
    
        sql = "INSERT INTO empleado (nombreEmple, apellidoEmple, docuEmple, cargo, salarioB, horasExtra, boificacion, salud, pension, salarioNeto, idDep) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        
        datos = (nombres, apellidos, doc_emplea, cargo, salariobru, horasex, bonificacion, salud, pension, salarioneto, departamento)
        cursor.execute(sql, datos)
        con.commit()
        print("Empleado guardado en la base de datos")
    else:
        print("El departamento no existe, por favor registre el departamento antes de registrar el empleado")
    return redirect(url_for("inicio"))

@apps.route('/eliminar_empleado/<int:id>')
def eliminar_empleado(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    con= conectar()
    cursor = con.cursor()
    sql = "DELETE FROM empleado WHERE idEmple = %s"
    cursor.execute(sql, (id,))
    con.commit()
    flash("empleado eliminado")
    cursor.close()
    con.close()
    return redirect(url_for('inicio'))


@apps.route('/editar_usuario/<int:id>')
def editar_usuario(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()
    
    sql1 = "SELECT * FROM usuario WHERE idUsuario = %s"
    cursor.execute(sql1, (id,))
    usuario = cursor.fetchone()
    
    cursor.close()
    con.close()
    
    return render_template('editarusuario.html', usu=usuario)

@apps.route('/actualizar_usuario/<int:id>', methods=['POST'])
def actualizar_usuario(id):
    id = request.form['id']
    usuario = request.form['usuario']   
    password = request.form['password']

    con = conectar()
    cursor = con.cursor()
    
    sql = "UPDATE usuario SET usuario = %s, pasword = %s WHERE idUsuario = %s"
    
    cursor.execute(sql, (usuario, password, id))
    con.commit()
    
    cursor.close()
    con.close()
    return redirect(url_for('inicio'))

@apps.route('/editar_empleado/<int:id>')
def editar_empleado(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()
    
    sql1 = "SELECT * FROM empleado WHERE idEmple = %s"
    cursor.execute(sql1, (id,))
    empleado = cursor.fetchone()
    
    cursor.close()
    con.close()
    
    return render_template('editarempleado.html', emple=empleado)

@apps.route('/actualizar_empleado/<int:id>', methods=['POST'])
def actualizar_empleado(id):
    id = request.form['id']
    nombre = request.form['usuario']
    apellido = request.form['txtapellido']
    cargo = request.form['txtcargo']
    horas = int(request.form['txthorasextras'])
    departamento = request.form['txtdepartamento']
    bonificacion = float(request.form['txtbonificacion'])
    
    def salario_base():
        if cargo.lower() == "gerente":
            return 5000000
        elif cargo.lower() == "administrador":
            return 3500000
        elif cargo.lower() == "contador":
            return 2500000
        else:
            return 1800000
    

    salarioBase = salario_base()
    Hextra = horas * 3000
    salariobru = salarioBase + Hextra + bonificacion
    salud = salariobru * 0.04
    pension = salariobru * 0.04
    salarioneto = salariobru - salud - pension

    con = conectar()
    cursor = con.cursor()
    sqldepa = "SELECT idArea FROM departamento WHERE nombreArea = %s"
   
    cursor.execute(sqldepa, (departamento,))
    resultado = cursor.fetchone()
    if resultado:
        departamento = resultado[0]
    
        sql = "UPDATE empleado SET nombreEmple = %s, apellidoEmple = %s, cargo = %s, salarioB = %s, horasExtra = %s, boificacion = %s, salud = %s, pension = %s, salarioNeto = %s, idDep = %s WHERE idEmple = %s"
        
        datos = (nombre, apellido, cargo, salariobru, horas, bonificacion, salud, pension, salarioneto, departamento, id)
        cursor.execute(sql, datos)
        con.commit()
        
        cursor.close()
        con.close()
        
    if session.get('rol') == "administrador":
        return redirect(url_for("inicio"))
    else:
        return redirect(url_for("inicio_empleado"))

@apps.route('/inicio_empleado')
def inicio_empleado():
    if  'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()


    cursor.execute("SELECT e.nombreEmple, e.apellidoEmple, e.cargo, d.nombreArea, e.horasExtra, e.boificacion, e.salarioB, e.salarioNeto FROM empleado e INNER JOIN departamento d ON e.idDep = d.idArea INNER JOIN usuario u ON e.docuEmple = u.docuEmple WHERE u.usuario = %s", (session['usuario'],))
    empleado = cursor.fetchone()

    print (empleado)
    print("Usuario en sesión:", session.get('usuario'))
    
    cursor.close()
    con.close()

    return render_template('panelempleado.html', emple = empleado)

@apps.route('/editar_emple')
def editar_emple():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()
    
    sql1 = "SELECT e.* FROM empleado e INNER JOIN usuario u ON e.docuEmple = u.docuEmple  WHERE u.usuario = %s"
    cursor.execute(sql1, (session['usuario'],))
    empleado = cursor.fetchone()
    
    cursor.close()
    con.close()
    
    return render_template('empleado_edita.html', emple=empleado)

if __name__ == '__main__':
    apps.run(debug=True)
