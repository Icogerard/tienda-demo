"""Tienda demo. Versión corregida v3 (SR-01 a SR-05)."""
import hmac
import ipaddress
import os
import sqlite3
import subprocess

from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash

app = Flask(__name__)

SECRET_KEY = os.environ.get("TIENDA_SECRET_KEY", "")
DB_PATH = "tienda.db"


def get_db():
    return sqlite3.connect(DB_PATH)


def autenticado():
    esperado = os.environ.get("TIENDA_API_TOKEN", "")
    cabecera = request.headers.get("Authorization", "")
    if not esperado or not cabecera.startswith("Bearer "):
        return False
    recibido = cabecera[len("Bearer "):]
    return hmac.compare_digest(recibido.encode(), esperado.encode())


def init_db():
    db = get_db()
    db.execute("DROP TABLE IF EXISTS usuarios")
    db.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nombre TEXT, rol TEXT, password TEXT)"
    )
    usuarios = [
        ("ana", "admin", "admin123"),
        ("luis", "cliente", "luis123"),
        ("maria", "cliente", "maria123"),
    ]
    for nombre, rol, pwd in usuarios:
        db.execute(
            "INSERT INTO usuarios (nombre, rol, password) VALUES (?, ?, ?)",
            (nombre, rol, generate_password_hash(pwd)),
        )
    db.commit()
    db.close()


@app.route("/usuario")
def buscar_usuario():
    if not autenticado():
        return jsonify({"error": "no autenticado"}), 200
    nombre = request.args.get("nombre", "")
    db = get_db()
    filas = db.execute(
        "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?", (nombre,)
    ).fetchall()
    db.close()
    return jsonify(filas)


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        return jsonify({"error": "host inválido: se espera una dirección IP"}), 400
    try:
        salida = subprocess.run(
            ["ping", "-c", "1", host], capture_output=True, text=True, timeout=5
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return jsonify({"error": "ping no disponible"}), 503
    return jsonify({"salida": salida.stdout})


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
