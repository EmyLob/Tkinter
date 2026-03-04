from nuemros import numero

class Calculadora:
    def __init__(self,fecha): 
        self.fecha=fecha
        self.resultado = ""
        self.operacion=""
        self.texto_tabla=""

    def get_fecha(self):
        return self.fecha
    def set_fecha(self, fecha):
        self.fecha=fecha
    def get_operacion(self):
        return self.operacion
    def set_operacion(self, operacion):
        self.operacion=operacion
    def get_texto_tabla(self):
        return self.texto_tabla
    def set_texto_tabla(self, texto_tabla):
        self.texto_tabla=texto_tabla
    
    def operar(self, operacion, num1, num2):
        operacion = operacion.lower()
        self.operacion=operacion
        
        if operacion == "sumar":
            self.resultado = self._hacer_suma(num1, num2)
        elif operacion == "restar":
            self.resultado = self._hacer_resta(num1, num2)

        elif operacion == "dividir":
            self.resultado = self._hacer_division(num1, num2)

        elif operacion == "multiplicar":
            self.resultado = self._hacer_multiplicacion(num1, num2)
            
        else:
            return "Operación no válida"
        return self.resultado


    def _hacer_suma(self, num1, num2):
        return num1 + num2

    def _hacer_resta(self, num1, num2):
        return num1 - num2

    def _hacer_division(self, num1, num2):
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: no se puede dividir entre 0"

    def _hacer_multiplicacion(self, num1, num2):
        return num1 * num2



    def imprimir_operacion (self, resultado):
        print(f"El resultado es: {resultado}")

    def guardar_info(self, obj_usuario):
        self.texto_tabla += f"Cedula: {obj_usuario.get_ID()}\n"
        self.texto_tabla += f"Nombre: {obj_usuario.get_nombre()}\n"
        self.texto_tabla += f"Tipo operacion: {self.operacion}\n"
        self.texto_tabla += f"Resultado: {self.resultado}\n"
        self.texto_tabla += f"Fecha: {self.fecha}\n"
        
        
    def mostar_info(self):
        return self.texto_tabla
        
    