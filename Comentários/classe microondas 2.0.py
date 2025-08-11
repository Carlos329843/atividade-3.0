class Microondas:
    def __init__(self, potencia_maxima, capacidade):
        """
        Inicializa um objeto Microondas com:
        - potencia_maxima: em watts
        - capacidade: em litros
        - ligado: estado inicial desligado
        - tempo_restante: inicia em 0
        - porta_aberta: estado inicial fechado
        - potencia_atual: potência sendo usada atualmente
        """
        self.potencia_maxima = potencia_maxima
        self.capacidade = capacidade
        self.ligado = False
        self.tempo_restante = 0
        self.porta_aberta = False
        self.potencia_atual = 0

    def abrir_porta(self):
        """Abre a porta do microondas e desliga o aparelho se estiver funcionando"""
        if self.ligado:
            self.desligar()
        self.porta_aberta = True
        return "Porta aberta."

    def fechar_porta(self):
        """Fecha a porta do microondas"""
        self.porta_aberta = False
        return "Porta fechada."

    def ligar(self, tempo, potencia_percentual):
        """
        Liga o microondas com tempo e potência específicos
        - tempo: em segundos (deve ser > 0)
        - potencia_percentual: porcentagem da potência máxima (1-100)
        Retorna mensagem de status
        """
        if self.porta_aberta:
            return "Erro: Feche a porta primeiro."
        
        if tempo <= 0:
            return "Erro: Tempo deve ser maior que zero."
        
        if not (1 <= potencia_percentual <= 100):
            return "Erro: Potência deve estar entre 1% e 100%."
        
        self.ligado = True
        self.tempo_restante = tempo
        self.potencia_atual = (potencia_percentual / 100) * self.potencia_maxima
        return f"Microondas ligado por {tempo}s a {potencia_percentual}% ({self.potencia_atual:.0f}W)"

    def desligar(self):
        """Desliga o microondas"""
        self.ligado = False
        self.tempo_restante = 0
        self.potencia_atual = 0
        return "Microondas desligado."

    def tick(self):
        """
        Simula a passagem de 1 segundo no microondas
        Retorna mensagem de status ou None se não houver atualização
        """
        if not self.ligado:
            return None
        
        if self.tempo_restante > 0:
            self.tempo_restante -= 1
            if self.tempo_restante == 0:
                self.desligar()
                return "Comida pronta! Microondas desligado automaticamente."
            return f"Aquecendo... {self.tempo_restante}s restantes"
        return None

    def status(self):
        """Retorna string com o status atual do microondas"""
        status = [
            f"Microondas {'LIGADO' if self.ligado else 'DESLIGADO'}",
            f"Potência: {self.potencia_atual:.0f}W/{self.potencia_maxima}W",
            f"Tempo restante: {self.tempo_restante}s",
            f"Porta: {'ABERTA' if self.porta_aberta else 'FECHADA'}",
            f"Capacidade: {self.capacidade}L"
        ]
        return "\n".join(status)


# Teste da classe Microondas
if __name__ == "__main__":
    print("\n=== Teste da Classe Microondas ===")
    meu_microondas = Microondas(1000, 25)
    
    print("\n1. Status inicial:")
    print(meu_microondas.status())
    
    print("\n2. Tentar ligar com porta aberta:")
    print(meu_microondas.abrir_porta())
    print(meu_microondas.ligar(30, 80))
    
    print("\n3. Fechar porta e ligar:")
    print(meu_microondas.fechar_porta())
    print(meu_microondas.ligar(30, 80))
    
    print("\n4. Simular funcionamento:")
    for _ in range(5):
        resultado = meu_microondas.tick()
        if resultado:
            print(resultado)
    
    print("\n5. Abrir porta durante operação:")
    print(meu_microondas.abrir_porta())
    
    print("\n6. Status final:")
    print(meu_microondas.status())