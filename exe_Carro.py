#ATIVIDADE 4
class Carro:
    def __init__(self,modelo, ):
        self.modelo = modelo
        self.velocidade = 0
        
    def acelerar(self, valor):
        self.velocidade += valor
        print(f"Acelerou {self.velocidade}!")
    
    def frear(self, valor):
      self.velocidade -= valor
      print(f"Freiou {self.velocidade}!")
      
    def status(self):
        return(f"Modelo: {self.modelo}, Velocidade Atual: {self.velocidade}")
        
c1 = Carro("Onix")
c1.acelerar(40)
c1.frear(20)
print(c1.status())