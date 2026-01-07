from flask import Flask, request, jsonify, render_template
import math

app = Flask(__name__)

TRATAMIENTOS = {
    "axilas": 15,
    "rebaje full": 30,
    "crioplipolisis": 45,
    "piernas completas": 45,
    "hifu lifting facial": 45,
    "limpieza facial": 60,
    "bozo": 15,
    "media pierna": 30,
    "rostro completo": 45,
    "radiofrecuencia": 30,
    "medio rostro": 30,
    "brazos completos": 45,
    "reductivo-reafirmante": 45,
    "zona xs": 15,
    "cuerpo completo": 120,
    "rebaje largo": 20,
    "pink glow": 45,
    "medio brazo": 25,
    "rebaje corto": 15,
    "menton": 15,
    "metodo root": 60,
    "presoterapia": 40,
    "patillas": 15,
    "hifu cuello": 45,
    "gluteos": 25,
    "espalda completa": 30,
    "abdomen": 20
}

@app.route("/")
def index():
    return render_template("calculo_valor.html", tratamientos=TRATAMIENTOS)

@app.route("/calcular", methods=["POST"])
def calcular():
    data = request.get_json()

    duracion = int(data["duracion"])
    sesiones = int(data["sesiones"])

    valor_min = math.ceil(duracion * 50000 / 60)
    valor_ideal = math.ceil(valor_min * 1.5)

    return jsonify({
        "minimo_por_sesion": valor_min,
        "ideal_por_sesion": valor_ideal,
        "minimo_tratamiento": valor_min * sesiones,
        "ideal_tratamiento": valor_ideal * sesiones
    })

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


