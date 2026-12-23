class Resultado:
    def __init__(self, codigo_aluno, codigo_atividade, estado, classificacao, tempo_gasto_min):
        # interliga um aluno a uma atividade; classificacao pode ser None (se vazia no CSV)
        self.codigo_aluno = codigo_aluno
        self.codigo_atividade = codigo_atividade
        self.estado = estado
        self.classificacao = classificacao
        self.tempo_gasto_min = tempo_gasto_min

    # getters e setters
    def get_codigo_aluno(self):
        return self.codigo_aluno

    def set_codigo_aluno(self, codigo_aluno):
        self.codigo_aluno = codigo_aluno

    def get_codigo_atividade(self):
        return self.codigo_atividade

    def set_codigo_atividade(self, codigo_atividade):
        self.codigo_atividade = codigo_atividade

    def get_estado(self):
        return self.estado

    def set_estado(self, estado):
        self.estado = estado

    def get_classificacao(self):
        return self.classificacao

    def set_classificacao(self, classificacao):
        self.classificacao = classificacao

    def get_tempo_gasto_min(self):
        return self.tempo_gasto_min

    def set_tempo_gasto_min(self, tempo_gasto_min):
        self.tempo_gasto_min = tempo_gasto_min

    # Define como o resultado aparece quando print
    def __str__(self):
        if self.classificacao is None:
            nota = "-"
        else:
            nota = f"{self.classificacao}"
        return f"{self.codigo_aluno} | {self.codigo_atividade} | {self.estado} | Nota: {nota} | Tempo: {self.tempo_gasto_min} min"