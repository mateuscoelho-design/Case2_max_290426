from flask import Flask, jsonify, request

class UsuarioViewWeb:

    def __init__(self):
        self.app = Flask(__name__)
        self.controller = None
        self._configurar_rotas()

    def set_controller(self, controller):
        self.controller = controller

    def _configurar_rotas(self):

        @self.app.route("/")
        def home():
            return jsonify({
                "status": "ok",
                "mensagem": "API de Usuários ativa 🚀",
                "endpoints": {
                    "GET /usuarios": "Listar usuários",
                    "POST /usuarios": "Criar usuário"
                }
            })

        @self.app.route("/usuarios", methods=["GET"])
        def listar():
            usuarios = self.controller.listar_usuarios_api()

            return jsonify({
                "status": "success",
                "total": len(usuarios),
                "dados": usuarios
            })

        @self.app.route("/usuarios", methods=["POST"])
        def criar():
            data = request.json

            if not data:
                return jsonify({
                    "status": "error",
                    "mensagem": "JSON não enviado"
                }), 400

            nome = data.get("nome")
            email = data.get("email")

            if not nome or not email:
                return jsonify({
                    "status": "error",
                    "mensagem": "Nome e email são obrigatórios"
                }), 400

            resultado = self.controller.criar_usuario_api(nome, email)

            if "erro" in resultado:
                return jsonify({
                    "status": "error",
                    "mensagem": resultado["erro"]
                }), 400

            return jsonify({
                "status": "success",
                "mensagem": resultado["mensagem"]
            }), 201

    def run(self):
        self.app.run(debug=True)