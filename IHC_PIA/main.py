from flask import Flask, render_template, request, redirect, url_for, session
from firestore_connect import init_firestore, guardar_usuario, obtener_usuario_por_email
from datetime import datetime

app = Flask(__name__)
app.secret_key = "clave-segura"

db = init_firestore()

# -------------------------
# RUTA DE INICIO
# -------------------------
@app.route("/")
def inicio():
    return render_template("PantallaDeInicio.html")

# -------------------------
# REGISTRO
# -------------------------
@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        email = request.form["email"]
        matricula = request.form["matricula"]
        password = request.form["password"]

        guardar_usuario(email, matricula, password)
        return redirect("/")
    return render_template("PantallaDeRegistro.html")

# -------------------------
# LOGIN
# -------------------------
@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")

    usuario = obtener_usuario_por_email(email)

    if usuario is None:
        return "Usuario no encontrado", 400

    if usuario.get("password") != password:
        return "Contraseña incorrecta", 400

    # Guardar sesión
    session["email"] = usuario["email"]
    session["matricula"] = usuario["matricula"]

    return redirect("/inicial")

# -------------------------
# GUARDAR EMOCIÓN
# -------------------------
@app.route("/guardar_emocion", methods=["POST"])
def guardar_emocion():
    emocion = request.form.get("emocion")

    if "email" not in session:
        return redirect("/")

    email = session["email"]

    db.collection("emociones").add({
        "email": email,
        "emocion": emocion,
        "fecha": datetime.now()
    })

    return render_template("EmocionRegistrada.html", emocion=emocion)

# -------------------------
# PANTALLA INICIAL (emociones)
# -------------------------
@app.route("/inicial")
def inicial():
    return render_template("PantallaInicial.html")

# -------------------------
# PERFIL
# -------------------------
@app.route("/perfil")
def perfil():
    if "email" not in session:
        return redirect("/")

    email = session["email"]
    matricula = session.get("matricula", "")

    registros = db.collection("emociones") \
        .where("email", "==", email) \
        .order_by("fecha", direction="DESCENDING") \
        .get()

    historial = []
    for doc in registros:
        d = doc.to_dict()
        # dar formato de fecha legible
        fecha = d.get("fecha")
        if fecha:
            try:
                d["fecha"] = fecha.strftime("%Y-%m-%d %H:%M:%S")
            except:
                d["fecha"] = str(fecha)
        historial.append(d)

    usuario = {"email": email, "matricula": matricula}

    return render_template("PantallaDePerfil.html", historial=historial, usuario=usuario)

# -------------------------
# RUTAS PARA PANTALLAS AGREGADAS
# -------------------------
@app.route("/cuestionario")
def cuestionario():
    return render_template("cuestionario_socioemocional.html")

@app.route("/evaluaciones")
def evaluaciones():
    return render_template("evaluaciones.html")

@app.route("/ia-apoyo")
def ia_apoyo():
    return render_template("ia_apoyo.html")

@app.route("/recomendaciones")
def recomendaciones():
    return render_template("recomendaciones.html")

@app.route("/orientacion")
def orientacion():
    return render_template("orientacion_profesional.html")

@app.route("/ayuda_soporte")
def ayuda_soporte():
    return render_template("ayuda_soporte.html")

@app.route("/meditacion")
def meditacion():
    return render_template("meditacion_guiada.html")

@app.route("/autocuidado")
def autocuidado():
    return render_template("Pantalla_autocuidado.html")

@app.route("/respiracion-profunda")
def respiracion_profunda():
    return render_template("respiracion_profunda.html")

@app.route("/tips-estres")
def tips_estres():
    return render_template("tips_estres.html")

@app.route("/privacidad")
def privacidad():
    return render_template("Privacidad.html")

@app.route("/notificaciones")
def notificaciones():
    return render_template("Pantalla_notificaciones.html")

@app.route("/ejercicios-recomendados")
def ejercicios_recomendados():
    return render_template("ejercicios_recomendados.html")

#-------------------------
#login form cruds
#------------------------
@app.route("/crud")
def crud():
    return render_template("forms_crud.html")

# -------------------------
# LOGOUT
# -------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/pantallaDeInicio.html")

# -------------------------
# EJECUCIÓN LOCAL
# -------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, debug=True)

