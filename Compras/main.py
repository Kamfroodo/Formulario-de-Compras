from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            edad = int(request.form['edad'])
            tarros = int(request.form['tarros'])
        except ValueError:
            return render_template('ejercicio1.html',
                                   error="Error: Ingresa números válidos para Edad y Cantidad de Tarros.")

        PRECIO_TARRO = 9000
        total_sin_descuento = tarros * PRECIO_TARRO
        porcentaje_descuento = 0.0

        if 18 <= edad <= 30:
            porcentaje_descuento = 0.15
        elif edad > 30:
            porcentaje_descuento = 0.25

        descuento_monto = total_sin_descuento * porcentaje_descuento
        total_a_pagar = total_sin_descuento - descuento_monto

        return render_template('ejercicio1.html',
                               nombre=nombre,
                               total_sin_descuento=total_sin_descuento,
                               descuento_monto=descuento_monto,
                               total_a_pagar=total_a_pagar,
                               calculo_hecho=True)

    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    # Nueva estructura: {'usuario': {'password': 'contraseña', 'role': 'rol'}}
    USUARIOS_VALIDOS = {
        'juan': {'password': 'admin', 'role': 'administrador'},
        'pepe': {'password': 'user', 'role': 'usuario'}
    }

    if request.method == 'POST':
        nombre = request.form['nombre'].lower()  # Convertir a minúsculas para coincidencia
        contrasena = request.form['contrasena']

        mensaje = ""
        clase_mensaje = ""

        if nombre in USUARIOS_VALIDOS:
            user_data = USUARIOS_VALIDOS[nombre]

            if user_data['password'] == contrasena:
                # Éxito: Generar mensaje específico según el rol
                rol = user_data['role']
                mensaje = f"Bienvenido {rol} {nombre}"
                clase_mensaje = "success"
            else:
                # Error: Contraseña incorrecta
                mensaje = "Error: Nombre de usuario o contraseña incorrectos."
                clase_mensaje = "error"
        else:
            # Error: Usuario no existe
            mensaje = "Error: Nombre de usuario o contraseña incorrectos."
            clase_mensaje = "error"

        return render_template('ejercicio2.html',
                               nombre_ingresado=nombre,
                               mensaje=mensaje,
                               clase_mensaje=clase_mensaje)

    return render_template('ejercicio2.html')


if __name__ == '__main__':
    app.run(debug=True)