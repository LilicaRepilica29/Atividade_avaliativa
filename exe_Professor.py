#ATIVIDADE 8
class Professor:
    
    def __init__(self, nome, disciplina):
        self.nome = nome
        self.disciplina = disciplina
        
    def lecionar(self):
        print(f"O professor: {self.nome} ministra a disciplina: {self.disciplina}")
        
Prof1 = Professor("Arthur", "Biologia")
Prof1.lecionar()