#ATIVIDADE 2
class Aluno:
    
    def __init__(self, nome, nota1, nota2):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
      
    def calcular_media(self):
        return (self.nota1 + self.nota2)/2
        
    def situacao(self):
        if (self.calcular_media() >= 7):
            return ("Aprovado!")
        else:
            return("Reprovado!")
            
a1 = Aluno("Livia", 10, 20)
print(a1.calcular_media())
print(a1.situacao())