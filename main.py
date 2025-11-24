from flask import Flask, render_template, request

app = Flask(__name__)

# --- PÁGINA PRINCIPAL ---
@app.route("/")
def index():
    return render_template("index.html")


# --- EJERCICIO 1 ---
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        edad = int(request.form.get("edad"))
        cantidad = int(request.form.get("cantidad"))

        precio = 9000 * cantidad
        descuento = 0

        if 18 <= edad <= 30:
            descuento = precio * 0.15
        elif edad > 30:
            descuento = precio * 0.25

        total = precio - descuento

        resultado = (
            f"Nombre del cliente: {nombre}\n"
            f"Total sin descuento: ${precio}\n"
            f"El descuento es: ${descuento}\n"
            f"El total a pagar es: ${total}"
        )
        return render_template("ejercicio1.html", resultado=resultado)

    return render_template("ejercicio1.html")


# --- EJERCICIO 2 (LOGIN) ---
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    usuarios = {"juan": "admin", "pepe": "user"}

    if request.method == "POST":
        usuario = request.form.get("usuario")
        clave = request.form.get("clave")

        if usuario in usuarios and usuarios[usuario] == clave:
            tipo = "administrador" if usuario == "juan" else "usuario"
            return render_template("ejercicio2.html", mensaje=f"Bienvenido {tipo} {usuario}")

        return render_template("ejercicio2.html", error="Usuario o contraseña incorrectos")

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)
