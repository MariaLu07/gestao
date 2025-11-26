from flask import Flask, request, jsonify, render_template
import firebase_admin
from firebase_admin import credentials, db

# Inicializa o app Flask
app = Flask(__name__)

# ---- CONFIGURAÇÃO DO FIREBASE ----
cred = credentials.Certificate("cadastro-11ff0-firebase-adminsdk-fbsvc-081174598b.json")  # sua credencial JSON
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://cadastro-11ff0-default-rtdb.firebaseio.com/"
})

@app.route("/cadastro", methods=["POST"])
def cadastro():
    data = request.form

    nome = data.get("fullname")
    email = data.get("email")
    telefone = data.get("phone")
    senha = data.get("password")
    confirmar = data.get("confirm-password")

    # Validações básicas
    if senha != confirmar:
        return jsonify({"status":"erro", "mensagem":"As senhas não coincidem."})

    if len(senha) < 8:
        return jsonify({"status":"erro", "mensagem":"A senha deve ter pelo menos 8 caracteres."})

    # Envia para o Firebase
    ref = db.reference("usuarios")
    novo_usuario = ref.push({
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "senha": senha
    })

    return jsonify({"status":"ok", "mensagem":"Usuário cadastrado com sucesso!"})

if __name__ == "__main__":
    app.run(debug=True)
