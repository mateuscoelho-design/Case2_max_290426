from service.usuario_service import UsuarioService

class UsuarioController:

    def __init__(self, view):
        self.service = UsuarioService()
        self.view = view

    # API - criar usuário
    def criar_usuario_api(self, nome, email):
        try:
            self.service.criar_usuario(nome, email)
            return {"mensagem": "Usuário criado com sucesso!"}
        except Exception as e:
            return {"erro": str(e)}

    # API - listar usuários
    def listar_usuarios_api(self):
        usuarios = self.service.listar_usuarios()
        return [
            {"id": u.id, "nome": u.nome, "email": u.email}
            for u in usuarios
        ]