
class ContaBancaria:
    def __init__(self, titular, saldo=0):
        """
        Construtor da classe ContaBancaria
        :param titular: Nome do titular da conta (string)
        :param saldo: Saldo inicial da conta (float, padrão 0)
        """
        self.__titular = titular  # Define o nome do titular como atributo privado
        self.__saldo = saldo      # Define o saldo inicial como atributo privado

    def depositar(self, valor):
        """
        Realiza um depósito na conta se o valor for positivo
        :param valor: Valor a ser depositado (float)
        """
        if valor > 0:
            self.__saldo += valor  # Adiciona o valor ao saldo
            print(f"Depósito de R${valor:.2f} realizado. Novo saldo: R${self.__saldo:.2f}")
        else:
            print("Erro: O valor do depósito deve ser positivo.")  # Valor inválido

    def sacar(self, valor):
        """
        Realiza um saque da conta se houver saldo suficiente
        :param valor: Valor a ser sacado (float)
        """
        if valor > 0:
            if self.__saldo >= valor:
                self.__saldo -= valor  # Subtrai o valor do saldo
                print(f"Saque de R${valor:.2f} realizado. Novo saldo: R${self.__saldo:.2f}")
            else:
                print("Erro: Saldo insuficiente para realizar o saque.")  # Saldo insuficiente
        else:
            print("Erro: O valor do saque deve ser positivo.")  # Valor inválido

    def get_saldo(self):
        """
        Retorna o saldo atual da conta
        :return: Saldo atual (float)
        """
        return self.__saldo  # Retorna o valor do saldo

    def get_titular(self):
        """
        Retorna o nome do titular da conta
        :return: Nome do titular (string)
        """
        return self.__titular  # Retorna o nome do titular


# Demonstração do uso da classe
if __name__ == "__main__":
    print("\n--- Sistema Bancário com Encapsulamento ---\n")
    
    # Cria uma conta bancária para João com saldo inicial de R$1000
    conta_joao = ContaBancaria("João", 1000)
    print(f"Conta criada para {conta_joao.get_titular()} com saldo inicial de R${conta_joao.get_saldo():.2f}")
    
    # Realiza um depósito de R$500
    conta_joao.depositar(500)
    
    # Realiza um saque de R$200
    conta_joao.sacar(200)
    
    # Exibe o saldo atual da conta
    print(f"\nSaldo atual da conta do {conta_joao.get_titular()}: R${conta_joao.get_saldo():.2f}")
    
    # Tenta acessar diretamente o atributo privado __saldo (deve gerar erro)
    print("\nTentando acessar atributo privado diretamente:")
    try:
        print(conta_joao.__saldo)  # Isso deve gerar um erro de atributo
    except AttributeError as e:
        print(f"Erro ao acessar atributo privado: {e}")  # Mensagem de erro capturada
    
    print("\n--- Fim da demonstração ---")
