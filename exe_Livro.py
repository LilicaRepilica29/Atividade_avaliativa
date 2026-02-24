#ATIVIDADE 5
class Livro:
    
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor 
        self.paginas = paginas
        
    def detalhes(self):
        print(f"Titulo: {self.titulo}, Autor: {self.autor}, Paginas: {self.paginas}")
        
    def longo(self):
        if (self.paginas > 300):
            print("True")
            
        else:
            print("False")
            
l1 = Livro("Melhor do que nos filmes", "Lynn Painter", 350)
l1.detalhes()
l1.longo()