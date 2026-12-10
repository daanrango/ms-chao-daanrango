import os
from flask import Flask, jsonify

app = Flask(__name__)

# Endpoints disponibles
endpoints = {
    "GET /chao": "Mensaje de despedida",
    "GET /live": "Estado de salud del servicio"
}

# Raiz del microservicio
@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "endpoints-disponibles": endpoints,
        "service": "ms-chao",
        "message": "Bienvenido al microservicio ms-chao"
    })

# Endpoint principal
@app.route("/chao", methods=["GET"])
def chao():
    return jsonify({"message": "chao"})

# Estado de salud del servicio
@app.route("/live", methods=["GET"])
def live():
    return jsonify({"status": "ok"})

# Manejar rutas no encontradas
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Not Found",
        "message": "El endpoint solicitado no existe",
        "endpoints": endpoints
    }), 404

# Iniciar la aplicación
if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)