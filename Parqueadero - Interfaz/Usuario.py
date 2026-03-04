class Usuario:
    def __init__(self, id, nombre, tipo_usuario):
        self.id=id
        self.nombre=nombre
        self.tipo_usuario=tipo_usuario

    def set_id(self, id):
        self.id=id
    def get_id(self):
        return self.id
    def set_nombre(self, nombre):
        self.nombre=nombre
    def get_nombre(self):
        return self.nombre
    def set_tipo_usuario(self, usuario):
        self.tipo_usuario=usuario
    def get_tipo_usuario(self):
        return self.tipo_usuario
    
    def imprimir(self):
        print(f"id:{self.id} - nombre:{self.nombre}- tipo de usuario:{self.tipo_usuario}")
        
        
        