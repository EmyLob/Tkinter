class numero:
    def __init__(self, numero ):
        self.numero=numero
    
    def get_numero(self):
        return self.numero
    def set_numero(self, numero):
        self.numero=numero
    def mostar_info(self):
        print(f"El numero es: {self.numero}")
        