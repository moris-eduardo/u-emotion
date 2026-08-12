import firebase_admin
from firebase_admin import credentials, firestore
import os
import json

_db = None

def init_firestore():
    global _db
    if _db is not None:
        return _db

    # 1. Leer la variable FIREBASE_KEY desde el entorno (Render)
    firebase_key_json = os.environ.get("FIREBASE_KEY")

    if firebase_key_json:
        # Render → key viene como string → convertir a dict
        cred_dict = json.loads(firebase_key_json)
        cred = credentials.Certificate(cred_dict)
        firebase_admin.initialize_app(cred)
    else:
        # Modo local → usar el archivo físico
        cred_path = os.path.join(os.path.dirname(__file__), "firebase_key.json")
        cred = credentials.Certificate(cred_path)
        firebase_admin.initialize_app(cred)

    _db = firestore.client()
    return _db


def guardar_usuario(email, matricula, password):
    db = init_firestore()
    db.collection("usuarios").add({
        "email": email,
        "matricula": matricula,
        "password": password
    })


def obtener_usuario_por_email(email):
    db = init_firestore()
    docs = db.collection("usuarios").where("email", "==", email).get()
    for doc in docs:
        d = doc.to_dict()
        d["_id"] = doc.id
        return d
    return None