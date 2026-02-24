#ATIVIDADE 7
class Produto:
    
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco 
        self.quantidade = quantidade
        
    def valor_total(self):
        ValorTotal = (self.preco * self.quantidade)
        return ValorTotal
    
p1 = Produto("Sabonete", 2.50, 20)
print(p1.valor_total())