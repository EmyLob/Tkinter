from usurario import Usuario
from nuemros import numero
from calculadora import Calculadora

obj_usuario= Usuario("Estefan","234")
num1= numero(12)
num2= numero(4)
calculo=Calculadora("23/06/2025")

calculo.operar("sumar",12, 4)
calculo.guardar_info(obj_usuario)
print(calculo.mostar_info())
calculo.operar("Restar",12, 4)
calculo.guardar_info(obj_usuario)
print(calculo.mostar_info())