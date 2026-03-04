class Parqueadero:
    def __init__(self, user, car, entrada, salida, puesto, fecha, estado):
        self.user=user
        self.car=car 
        self.fecha= fecha
        self.puesto = puesto
        self.h_entrada=entrada
        self.h_salida=salida
        self.estado=estado
        self.texto_tabla = ""

    def get_h_salida(self):
        return self.h_salida

    def set_h_salida(self, nueva_h_salida):
        self.h_salida = nueva_h_salida

    def get_estado(self):
        return self.estado

    def set_estado(self, nuevo_estado):
        self.estado = nuevo_estado

    def guardar_info(self, obj_carro, obj_usuario):
        nom = obj_usuario.get_nombre()
        cedula = obj_usuario.get_id()
        self.texto_tabla += f"\nNombre: {nom}"
        self.texto_tabla += f"\nCedula: {cedula}"
        self.texto_tabla += f"\nTipo de usuario: {obj_usuario.get_tipo_usuario()}"
        self.texto_tabla += f"\nPlaca: {obj_carro.get_placa()}"
        self.texto_tabla += f"\nTipo de carro: {obj_carro.get_tipo_carro()}"
        self.texto_tabla += f"\nColor: {obj_carro.get_color()}"
        self.texto_tabla += f"\nPuesto: {self.puesto}"
        self.texto_tabla += f"\nFecha: {self.fecha}"
        self.texto_tabla += f"\nHora de entrada: {self.h_entrada}"
        self.texto_tabla += f"\nHora de salida: {self.h_salida}"
        self.texto_tabla += f"\nEstado: {self.estado}\n"


    def mostrar_tabla(self):
        return self.texto_tabla