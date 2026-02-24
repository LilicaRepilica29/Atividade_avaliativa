#ATIVIDADE 1
#CRIANDO CLASSE
class ContaBancaria:
    
#METODO CONSTRUTOR
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

#CRIANDO METODO
    def depositar(self, valor):
        self.saldo += valor
        
    def exibir_saldo(self):
        print(f"Titular: {self.titular}, Saldo: R$ {self.saldo}")

cb1 = ContaBancaria("Jamily", 2000.00)
cb1.depositar(300)
cb1.exibir_saldo()

