#ATIVIDADE 3
#CRIANDO CLASSE
class Produto:
    
#METODO CONSTRUTOR
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        
#CRIANDO METODO
    def aplicar_desconto(self, percentual):
       desconto = (self.preco * percentual) /100
       self.preco -= desconto
       
    
    def mostrar(self):
        return (f"Nome: {self.nome}, Preço: {self.preco}")
        
p1 = Produto("Perfume", 150)
p1.aplicar_desconto(20)
print(p1.mostrar())
