#ATIVIDADE 10
class Carro:
    
    def __init__(self, marca,ano):
        self.marca = marca
        self.ano = ano
        
    def mostrar_dados(self):
        print(f"Marca: {self.marca}, Ano: {self.ano}")
        
    def calcular_idade(self):
        ano_atual = 2026
        idade = ano_atual - self.ano
        print(f"A idade do carro é: {idade}")
        
Car1 = Carro("HB20", 2014)
Car1.mostrar_dados()
Car1.calcular_idade()