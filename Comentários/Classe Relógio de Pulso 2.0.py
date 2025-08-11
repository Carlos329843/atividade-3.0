# Definindo a classe Planta
class Planta:
    # Método construtor da classe
    def __init__(self, nome, especie):
        """Inicializa uma nova planta com nome, espécie, altura padrão e necessidade de água"""
        self.nome = nome          # Nome popular da planta
        self.especie = especie    # Nome científico da planta
        self.altura = 10          # Altura inicial em cm
        self.precisa_agua = True  # Flag indicando se precisa ser regada

    # Método para regar a planta
    def regar(self):
        """Altera o estado da planta para regada"""
        self.precisa_agua = False  # Marca que não precisa mais de água
        return f"{self.nome} foi regada."  # Retorna mensagem de confirmação

    # Método para fazer a planta crescer
    def crescer(self):
        """Faz a planta crescer se estiver regada, caso contrário pede para regar"""
        if self.precisa_agua:  # Verifica se precisa de água
            return f"Regue {self.nome} antes de crescer."  # Mensagem se precisar regar
        
        self.altura += 5  # Aumenta a altura em 5cm
        self.precisa_agua = True  # Marca que precisa ser regada novamente
        return f"{self.nome} cresceu! Altura atual: {self.altura}cm"  # Retorna mensagem de crescimento

    # Método para mostrar o status atual da planta
    def status(self):
        """Retorna string formatada com o estado atual da planta"""
        agua = "PRECISA de água" if self.precisa_agua else "NÃO precisa de água"  # Determina status de água
        return f"{self.nome} ({self.especie}) - {self.altura}cm | {agua}"  # Retorna string formatada

# Bloco de teste (executa apenas quando o arquivo é rodado diretamente)
if __name__ == "__main__":
    # Criando uma instância de Planta para teste
    minha_planta = Planta("Rosa", "Rosa spp.")

    # Testando os métodos
    print(minha_planta.status())     # Mostra estado inicial
    print(minha_planta.crescer())    # Tenta crescer sem regar (deve falhar)
    print(minha_planta.regar())      # Regando a planta
    print(minha_planta.crescer())    # Crescendo após regar
    print(minha_planta.status())     # Mostra novo estado após crescimento