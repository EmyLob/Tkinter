class Carro:
    def __init__(self, placa, tipo_carro,color):
        self.placa=placa
        self.tipo_carro=tipo_carro
        self.color=color

    def set_placa(self,placa):
        self.placa=placa
    def get_placa(self):
        return self.placa
    def set_tipo_carro(self, tipo):
        self.tipo_carro=tipo
    def get_tipo_carro(self):
        return self.tipo_carro
    def set_color(self, color):
        self.color=color
    def get_color(self):
        return self.color
    
    