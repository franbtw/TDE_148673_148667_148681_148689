class Atividade:
    def __init__(self, codigo_atividade, titulo, tema, tipo, duracao_prevista_min):
        # guardar os dados de cada atividade
        self.codigo_atividade = codigo_atividade
        self.titulo = titulo
        self.tema = tema
        self.tipo = tipo
        self.duracao_prevista_min = duracao_prevista_min

    # getter e setters 
    def get_codigo_atividade(self):
        return self.codigo_atividade

    def set_codigo_atividade(self, codigo_atividade):
        self.codigo_atividade = codigo_atividade

    def get_titulo(self):
        return self.titulo

    def set_titulo(self, titulo):
        self.titulo = titulo

    def get_tema(self):
        return self.tema

    def set_tema(self, tema):
        self.tema = tema

    def get_tipo(self):
        return self.tipo

    def set_tipo(self, tipo):
        self.tipo = tipo

    def get_duracao_prevista_min(self):
        return self.duracao_prevista_min

    def set_duracao_prevista_min(self, duracao_prevista_min):
        self.duracao_prevista_min = duracao_prevista_min

    # como a atividade aparece quando se faz print
    def __str__(self):
        return f"{self.codigo_atividade} - {self.titulo} ({self.tipo}, {self.duracao_prevista_min} min)"