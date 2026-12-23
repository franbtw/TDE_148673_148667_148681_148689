class Aluno:
    def __init__(self, codigo_aluno, nome, turma):
        # Guarda dados dos aluno...
        self.codigo_aluno = codigo_aluno
        self.nome = nome
        self.turma = turma

    # Getters (para ler) e setters (para alterar) cada atributo
    def get_codigo_aluno(self):
        return self.codigo_aluno

    def set_codigo_aluno(self, codigo_aluno):
        self.codigo_aluno = codigo_aluno

    def get_nome(self):
        return self.nome

    def set_nome(self, nome):
        self.nome = nome

    def get_turma(self):
        return self.turma

    def set_turma(self, turma):
        self.turma = turma

    # como o aluno aparece quando fizer print()
    def __str__(self):
        return f"{self.codigo_aluno} - {self.nome} ({self.turma})"