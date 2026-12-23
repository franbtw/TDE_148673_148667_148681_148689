class Meta:
    def __init__(self, codigo_meta, nome, indicador, valor_objetivo, relacao):
        # Guarda a condição definida pelo utilizador
        self.codigo_meta = codigo_meta
        self.nome = nome
        self.indicador = indicador
        self.valor_objetivo = valor_objetivo
        self.relacao = relacao

    # mais getters e setters
    def get_codigo_meta(self):
        return self.codigo_meta

    def set_codigo_meta(self, codigo_meta):
        self.codigo_meta = codigo_meta

    def get_nome(self):
        return self.nome

    def set_nome(self, nome):
        self.nome = nome

    def get_indicador(self):
        return self.indicador

    def set_indicador(self, indicador):
        self.indicador = indicador

    def get_valor_objetivo(self):
        return self.valor_objetivo

    def set_valor_objetivo(self, valor_objetivo):
        self.valor_objetivo = valor_objetivo

    def get_relacao(self):
        return self.relacao

    def set_relacao(self, relacao):
        self.relacao = relacao

    # retorna trues ou falses conforme o valor
    def cumprida(self, valor):
        if self.relacao == ">":
            return valor > self.valor_objetivo
        elif self.relacao == "<":
            return valor < self.valor_objetivo
        elif self.relacao == "==":
            return valor == self.valor_objetivo
        elif self.relacao == ">=":
            return valor >= self.valor_objetivo
        elif self.relacao == "<=":
            return valor <= self.valor_objetivo
        return False

    # Define como a meta aparece quando print
    def __str__(self):
        if self.indicador == "taxa_conclusao":
            unidade = "%"
        elif self.indicador == "classificacao_media":
            unidade = "pontos (0 a 100)"
        else:
            unidade = "min"
        return f"{self.codigo_meta} - {self.nome}: {self.indicador} {self.relacao} {self.valor_objetivo} {unidade}"