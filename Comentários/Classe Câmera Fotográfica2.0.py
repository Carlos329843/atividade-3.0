class CameraFotografica:
    def __init__(self, marca, modelo, megapixels, tipo_lente):
        """
        Inicializa uma câmera fotográfica com:
        - marca: fabricante (string)
        - modelo: versão/nome (string)
        - megapixels: resolução (float)
        - tipo_lente: descrição da lente (string)
        - fotos_tiradas: contador (int)
        - ligada: estado (bool)
        - memoria: capacidade em GB (int)
        - bateria: nível em % (int)
        - modo_atual: modo de disparo atual (string)
        """
        # Atributos básicos da câmera
        self.marca = marca              # Fabricante da câmera (ex: Canon, Nikon)
        self.modelo = modelo            # Modelo específico (ex: EOS R5)
        self.megapixels = megapixels    # Resolução do sensor em megapixels
        self.tipo_lente = tipo_lente    # Lente acoplada (ex: 24-70mm f/2.8)
        
        # Atributos de estado
        self.fotos_tiradas = 0         # Contador de fotos tiradas
        self.ligada = False            # Estado inicial desligado
        self.memoria = 64              # Capacidade total de armazenamento (GB)
        self.bateria = 100             # Nível inicial da bateria (100%)
        self.modo_atual = "Automático" # Modo de disparo padrão

    def ligar(self):
        """Liga a câmera se houver bateria disponível"""
        if self.bateria <= 0:          # Verifica se há bateria
            return "Bateria esgotada. Não é possível ligar."
        
        self.ligada = True             # Altera estado para ligado
        return f"{self.marca} {self.modelo} ligada. Bateria: {self.bateria}%"

    def desligar(self):
        """Desliga a câmera independentemente do estado"""
        self.ligada = False            # Altera estado para desligado
        return "Câmera desligada."

    def tirar_foto(self, modo=None):
        """
        Simula o ato de tirar uma foto com a câmera
        - modo: define o modo de disparo (opcional)
        """
        # Verificações prévias
        if not self.ligada:            # Câmera precisa estar ligada
            return "Erro: Ligue a câmera primeiro."
        
        if self.bateria <= 0:          # Verifica bateria
            self.ligada = False        # Desliga automaticamente
            return "Bateria esgotada. Câmera desligada."
        
        if self.memoria <= 0:          # Verifica espaço na memória
            return "Erro: Memória cheia."
        
        # Atualiza modo se fornecido
        if modo:
            self.modo_atual = modo      # Define novo modo de disparo
            
        # Efeitos da ação
        self.fotos_tiradas += 1        # Incrementa contador
        self.memoria -= 0.05           # Cada foto consome ~50MB (0.05GB)
        self.bateria -= 1              # Consome 1% de bateria
        
        # Retorna status atualizado
        return (f"Foto #{self.fotos_tiradas} tirada ({self.megapixels}MP) | "
                f"Modo: {self.modo_atual} | "
                f"Memória: {self.memoria:.1f}GB restantes | "
                f"Bateria: {self.bateria}%")

    def trocar_lente(self, nova_lente):
        """Troca a lente da câmera (só quando desligada)"""
        if self.ligada:                # Verifica se câmera está desligada
            return "Erro: Desligue a câmera para trocar a lente."
        
        self.tipo_lente = nova_lente   # Atualiza a lente
        return f"Lente trocada para: {nova_lente}"

    def carregar_bateria(self, quantidade):
        """Recarrega a bateria da câmera (máx 100%)"""
        self.bateria = min(100, self.bateria + quantidade)  # Limita a 100%
        return f"Bateria carregada para {self.bateria}%"

    def formatar_memoria(self):
        """Reseta o armazenamento da câmera (só quando desligada)"""
        if self.ligada:                # Verifica se câmera está desligada
            return "Erro: Desligue a câmera para formatar."
        
        self.memoria = 64              # Restaura capacidade total
        self.fotos_tiradas = 0         # Zera contador de fotos
        return "Memória formatada. Espaço disponível: 64GB"

    def status(self):
        """Retorna um relatório completo do estado da câmera"""
        status = [
            f"{self.marca} {self.modelo}",                     # Modelo completo
            f"Status: {'Ligada' if self.ligada else 'Desligada'}",  # Estado
            f"Lente: {self.tipo_lente}",                       # Lente atual
            f"Resolução: {self.megapixels}MP",                 # Resolução
            f"Modo atual: {self.modo_atual}",                  # Modo de disparo
            f"Fotos tiradas: {self.fotos_tiradas}",            # Contador
            f"Memória livre: {self.memoria:.1f}GB",            # Espaço livre
            f"Bateria: {self.bateria}%"                        # Nível bateria
        ]
        return "\n".join(status)  # Junta tudo com quebras de linha


# Teste da classe CameraFotografica
if __name__ == "__main__":
    print("\n=== Teste da Classe CameraFotografica ===")
    
    # 1. Criação do objeto câmera
    minha_camera = CameraFotografica(
        marca="Canon",
        modelo="EOS R5",
        megapixels=45.0,
        tipo_lente="RF 24-70mm f/2.8"
    )
    
    # 2. Teste das funcionalidades
    print("\n1. Status inicial:")
    print(minha_camera.status())  # Mostra configuração inicial
    
    print("\n2. Tentar tirar foto desligada:")
    print(minha_camera.tirar_foto())  # Deve falhar
    
    print("\n3. Ligar a câmera:")
    print(minha_camera.ligar())  # Liga a câmera
    
    print("\n4. Tirar algumas fotos:")
    print(minha_camera.tirar_foto("Retrato"))  # Foto no modo Retrato
    print(minha_camera.tirar_foto("Paisagem")) # Foto no modo Paisagem
    print(minha_camera.tirar_foto())           # Foto no modo atual
    
    print("\n5. Tentar trocar lente com câmera ligada:")
    print(minha_camera.trocar_lente("RF 70-200mm f/2.8"))  # Deve falhar
    
    print("\n6. Desligar e trocar lente:")
    print(minha_camera.desligar())  # Desliga câmera
    print(minha_camera.trocar_lente("RF 70-200mm f/2.8"))  # Troca lente
    
    print("\n7. Status após operações:")
    print(minha_camera.status())  # Mostra estado atualizado
    
    print("\n8. Simular bateria baixa:")
    minha_camera.bateria = 1     # Define bateria crítica
    print(minha_camera.ligar())   # Tenta ligar
    print(minha_camera.tirar_foto())  # Deve desligar automaticamente
    print(minha_camera.status())  # Mostra estado final
    
    print("\n9. Carregar bateria e formatar memória:")
    print(minha_camera.carregar_bateria(50))  # Carrega 50%
    print(minha_camera.formatar_memoria())    # Formata memória
    print(minha_camera.status())              # Mostra estado final