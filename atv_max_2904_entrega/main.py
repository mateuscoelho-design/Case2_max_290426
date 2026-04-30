from controller.usuario_controller import UsuarioController
from view.usuario_view import UsuarioViewWeb

def main():
    view = UsuarioViewWeb()
    controller = UsuarioController(view)
    view.set_controller(controller)
    view.run()

if __name__ == "__main__":
    main()