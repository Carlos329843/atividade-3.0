
class Smartphone:
    def __init__(self, marca, modelo, capacidade_bateria, armazenamento):
        # Inicializa os atributos do smartphone com os valores fornecidos
        self.marca = marca  # Marca do smartphone (ex: Samsung)
        self.modelo = modelo  # Modelo do smartphone (ex: Galaxy S23)
        self.capacidade_bateria = capacidade_bateria  # Capacidade total da bateria em mAh
        self.armazenamento = armazenamento  # Armazenamento interno em GB
        self.bateria_atual = capacidade_bateria  # Começa com a bateria cheia
        self.ligado = False  # Estado inicial: desligado
        self.tela_ligada = False  # Estado inicial da tela: desligada
    
    def ligar(self):
        # Liga o smartphone se houver bateria disponível
        if self.bateria_atual > 0:
            self.ligado = True  # Define o estado como ligado
            self.tela_ligada = True  # Liga a tela junto com o aparelho
            return f"{self.marca} {self.modelo} ligado."  # Mensagem de sucesso
        return "Bateria insuficiente para ligar."  # Mensagem de erro
    
    def desligar(self):
        # Desliga o smartphone e a tela
        self.ligado = False  # Define o estado como desligado
        self.tela_ligada = False  # Desliga a tela
        return "Smartphone desligado."  # Mensagem de confirmação
    
    def usar(self, minutos):
        # Simula o uso do smartphone por um número de minutos, consumindo bateria
        if not self.ligado:
            return "O smartphone está desligado."  # Não pode usar se estiver desligado
        
        if not self.tela_ligada:
            return "A tela está desligada. Toque para ligar."  # Tela precisa estar ligada
        
        consumo = minutos * 10  # Consumo de 10mAh por minuto de uso
        if consumo > self.bateria_atual:
            # Se o consumo for maior que a bateria atual, esgota a bateria
            self.bateria_atual = 0
            self.ligado = False
            self.tela_ligada = False
            return "Bateria esgotada. Smartphone desligado."  # Mensagem de desligamento
        
        self.bateria_atual -= consumo  # Reduz a bateria pelo consumo
        return f"Uso de {minutos} minutos. Bateria restante: {self.bateria_atual}mAh"  # Status da bateria
    
    def carregar(self, minutos):
        # Simula o carregamento da bateria por um número de minutos
        carga = minutos * 5  # Carrega 5mAh por minuto
        # Garante que a bateria não ultrapasse a capacidade máxima
        self.bateria_atual = min(self.bateria_atual + carga, self.capacidade_bateria)
        # Verifica se a bateria está cheia
        status = "Carregamento completo" if self.bateria_atual == self.capacidade_bateria else "Carregando"
        return f"{status}. Bateria atual: {self.bateria_atual}mAh"  # Mensagem de status
    
    def alternar_tela(self):
        # Liga ou desliga a tela sem desligar o smartphone
        if not self.ligado:
            return "Smartphone está desligado"  # Não pode alternar a tela se estiver desligado
        
        self.tela_ligada = not self.tela_ligada  # Inverte o estado da tela
        status = "ligada" if self.tela_ligada else "desligada"  # Define o status da tela
        return f"Tela {status}."  # Mensagem de status


# Teste da classe Smartphone corrigida
if __name__ == "__main__":
    print("\n=== Teste da Classe Smartphone Corrigida ===")
    
    # Cria uma instância de Smartphone
    meu_celular = Smartphone("Samsung", "Galaxy S23", 5000, 256)
    
    # Liga o smartphone
    print(meu_celular.ligar())  # Esperado: Samsung Galaxy S23 ligado.
    
    # Usa o smartphone por 30 minutos
    print(meu_celular.usar(30))  # Esperado: Bateria restante: 4700mAh
    
    # Desliga a tela
    print(meu_celular.alternar_tela())  # Esperado: Tela desligada.
    
    # Tenta usar com a tela desligada
    print(meu_celular.usar(5))  # Esperado: A tela está desligada.
    
    # Liga a tela novamente
    print(meu_celular.alternar_tela())  # Esperado: Tela ligada.
    
    # Carrega o smartphone por 60 minutos
    print(meu_celular.carregar(60))  # Esperado: Carregamento completo.
    
    # Desliga o smartphone
    print(meu_celular.desligar())  # Esperado: Smartphone desligado.
