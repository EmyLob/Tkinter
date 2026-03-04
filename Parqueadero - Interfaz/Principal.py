from Carro import Carro
from Parqueadero import Parqueadero
from Usuario import Usuario

Carro1=Carro("TJA-301", "Deportivo","Negro")
User1=Usuario( "1092929", "Carlos", "Cliente")
Parqueadero1=Parqueadero( User1, Carro1, "6:00 Am","10:00 Pm", "A-10","20/03/2026")

Carro2=Carro("TJP-221", "Clasico","Blanco")
User2=Usuario( "1098902", "Emy", "Cliente")
parqueadero1=Parqueadero( User2, Carro2, "9:00 Am","8:00 Pm","C-20","21/02/2026")

parqueadero1.guardar_info(Carro1,User1)
parqueadero1.guardar_info(Carro2,User2)
parqueadero1.mostrar_tabla()
