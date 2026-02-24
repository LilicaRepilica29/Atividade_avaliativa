#EXERCICIO EXTRA
#CLASSE ALUNO
class Aluno: 
    
    def __init__(self, nome, nota1, nota2):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
        
    def media(self):
        mediaAluno = (self.nota1 + self.nota2) /2
        return mediaAluno
    
    def situacao(self):
        print(f"A média do aluno(a): {self.nome}, é {self.media()}")
        
A1 = Aluno("Sofia Oliveira", 6.0, 12.5)

#CLASSE PROFESSOR
class Professor:
    
    def __init__(self, nome, disciplina):
        self.nome = nome
        self.disciplina = disciplina
        
    def apresentar(self):
        print(f"O professor(a): {self.nome}, Ministra a disciplina: {self.disciplina}")
        
#CLASSE TURMA
class Turma:
    
    def __init__(self, listaAlunos):
            self.listaAlunos = ["Anna Santos", "Kauã Ribeiro"]
        
    def adicionar_aluno(self):
        self.listaAlunos.append("Hadassa Souza")
        self.listaAlunos.append("Victor Moura")

    #DESISTI
    def listar_alunos(self): 


         
        