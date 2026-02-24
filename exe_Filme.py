#ATIVIDADE 6
class Filme:
    
    def __init__(self, titulo, duracao):
        self.titulo = titulo
        self.duracao = duracao
        
    def eh_longo(self):
        if (self.duracao > 120):
            print("True!")
        else:
            print("False!")  

f1 = Filme("Pânico", 111)  
f1.eh_longo()