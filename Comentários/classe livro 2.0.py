class Livro:
    def __init__(self, titulo, autor, paginas, genero):
        """
        Inicializa um objeto Livro com:
        - titulo: título da obra (string)
        - autor: nome do autor (string)
        - paginas: número total de páginas (int)
        - genero: gênero literário (string)
        - pagina_atual: inicia na página 1 (int)
        - aberto: estado inicial fechado (bool)
        - marcador: posição de página marcada (None inicialmente)
        """
        # Atributos básicos do livro
        self.titulo = titulo          # Armazena o título do livro
        self.autor = autor            # Armazena o nome do autor
        self.paginas = paginas        # Armazena o total de páginas
        self.genero = genero          # Armazena o gênero literário
        
        # Atributos de estado
        self.pagina_atual = 1        # Começa na página 1
        self.aberto = False           # Inicia fechado
        self.marcador = None         # Inicia sem marcador

    def abrir(self):
        """Abre o livro para leitura e retorna mensagem de status"""
        if not self.aberto:           # Se livro estiver fechado
            self.aberto = True        # Muda estado para aberto
            return f"Livro '{self.titulo}' aberto na página {self.pagina_atual}."
        return f"O livro já está aberto na página {self.pagina_atual}."

    def fechar(self):
        """Fecha o livro e retorna mensagem de status"""
        if self.aberto:              # Se livro estiver aberto
            self.aberto = False       # Muda estado para fechado
            return "Livro fechado."
        return "O livro já está fechado."

    def virar_pagina(self, quantidade=1):
        """
        Avança ou retrocede páginas no livro
        - quantidade: positivo avança, negativo retrocede
        Retorna mensagem com página atual ou erro
        """
        if not self.aberto:          # Verifica se livro está aberto
            return "Abra o livro primeiro."
        
        nova_pagina = self.pagina_atual + quantidade  # Calcula nova página
        
        # Verifica limites do livro
        if nova_pagina < 1:          # Não pode ser menor que 1
            return f"Erro: Não é possível retroceder além da página 1."
        
        if nova_pagina > self.paginas:  # Não pode ultrapassar total de páginas
            return f"Erro: O livro só tem {self.paginas} páginas."
        
        self.pagina_atual = nova_pagina  # Atualiza página atual
        # Determina ação (avançar ou retroceder)
        acao = "Avançou" if quantidade > 0 else "Retrocedeu"
        return f"{acao} {abs(quantidade)} página(s). Página atual: {self.pagina_atual}/{self.paginas}"

    def colocar_marcador(self):
        """Marca a página atual para retornar depois"""
        self.marcador = self.pagina_atual  # Armazena página atual no marcador
        return f"Marcador colocado na página {self.pagina_atual}."

    def voltar_ao_marcador(self):
        """Retorna à página marcada anteriormente"""
        if self.marcador is None:     # Verifica se existe marcador
            return "Nenhum marcador foi colocado."
        
        if not self.aberto:           # Verifica se livro está aberto
            return "Abra o livro primeiro."
        
        self.pagina_atual = self.marcador  # Retorna para página marcada
        return f"Retornou para a página marcada: {self.pagina_atual}."

    def informacoes(self):
        """Retorna string formatada com informações sobre o livro"""
        info = [
            f"Título: {self.titulo}",      # Linha com título
            f"Autor: {self.autor}",        # Linha com autor
            f"Gênero: {self.genero}",      # Linha com gênero
            f"Total de páginas: {self.paginas}",  # Linha com total de páginas
            f"Estado: {'Aberto' if self.aberto else 'Fechado'}",  # Estado atual
            # Mostra página atual apenas se livro estiver aberto
            f"Página atual: {self.pagina_atual}" if self.aberto else ""  
        ]
        # Filtra linhas vazias e junta com quebras de linha
        return "\n".join(filter(None, info))


# Teste da classe Livro
if __name__ == "__main__":
    print("\n=== Teste da Classe Livro ===")
    
    # 1. Criação do objeto livro
    meu_livro = Livro(
        titulo="Dom Casmurro",
        autor="Machado de Assis",
        paginas=256,
        genero="Romance"
    )
    
    # 2. Teste das funcionalidades
    print("\n1. Informações iniciais:")
    print(meu_livro.informacoes())  # Mostra estado inicial
    
    print("\n2. Tentar virar página com livro fechado:")
    print(meu_livro.virar_pagina())  # Deve falhar
    
    print("\n3. Abrir o livro:")
    print(meu_livro.abrir())  # Abre o livro
    
    print("\n4. Virar páginas:")
    print(meu_livro.virar_pagina(5))  # Avança 5 páginas
    print(meu_livro.virar_pagina(-2))  # Retrocede 2 páginas
    
    print("\n5. Usar marcador:")
    print(meu_livro.colocar_marcador())  # Marca página atual
    print(meu_livro.virar_pagina(10))   # Avança 10 páginas
    print(meu_livro.voltar_ao_marcador())  # Volta ao marcador
    
    print("\n6. Tentar virar páginas além do limite:")
    print(meu_livro.virar_pagina(300))  # Tentar avançar demais
    print(meu_livro.virar_pagina(-300))  # Tentar retroceder demais
    
    print("\n7. Fechar o livro:")
    print(meu_livro.fechar())  # Fecha o livro
    
    print("\n8. Informações finais:")
    print(meu_livro.informacoes())  # Mostra estado final