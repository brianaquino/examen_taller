class UsuarioService:

    def __init__(self, repository, broker):
        self.repository = repository
        self.broker = broker

    async def crear_usuario(self, usuario):

        await self.broker.enviar({
            "accion": "crear",
            "usuario": usuario.usuario,
            "contraseña": usuario.contraseña
        })

    def listar_usuarios(self):

        return self.repository.listar()

    async def actualizar_usuario(self, id, usuario):

        await self.broker.enviar({
            "accion": "actualizar",
            "id": id,
            "usuario": usuario.usuario,
            "contraseña": usuario.contraseña
        })

    async def eliminar_usuario(self, id):

        await self.broker.enviar({
            "accion": "eliminar",
            "id": id
        })