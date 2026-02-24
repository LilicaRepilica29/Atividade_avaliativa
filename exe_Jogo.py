#ATIVIDADE 9
class Jogo:
    
    def __init__(self, nome):
        self.nome = nome
        self.nivel = 1
        
    def subir_nivel(self):
         self.nivel += 1
         
    def exibir(self):     
        return (f"Nivel Atual: {self.nivel}")
        
    
j1 = Jogo("Pou")
j1.subir_nivel()
print(j1.exibir())