import os
import csv
from aluno import Aluno
from atividade import Atividade
from resultado import Resultado


class GestorDados:
    def __init__(self):
        # Encontra a pasta data a partir da localização deste ficheiro
        pasta_src = os.path.dirname(os.path.abspath(__file__))
        self.pasta_dados = os.path.join(pasta_src, "..", "data")

    # Tenta ler em UTF-8; se der erro de codificação
    # se ficheiro guardado em Windows-1252 pelo Excel, lê com cp1252
    def ler_linhas_csv(self, caminho):
        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                return list(csv.reader(ficheiro, delimiter=";"))
        except UnicodeDecodeError:
            with open(caminho, "r", encoding="cp1252") as ficheiro:
                return list(csv.reader(ficheiro, delimiter=";"))

    # Lê e valida o ficheiro alunos.csv
    def carregar_alunos(self):
        caminho = f"{self.pasta_dados}/alunos.csv"
        lista_alunos = []
        carregados = 0
        rejeitados = 0

        try:
            linhas = self.ler_linhas_csv(caminho)

            # Se o ficheiro estiver vazio, avisa e devolve None
            if len(linhas) == 0:
                print(f"Erro: o ficheiro '{caminho}' está vazio.")
                return None

            # Começa no índice 1 para ignorar a linha 1
            for i in range(1, len(linhas)):
                num_linha = i + 1
                linha = linhas[i]

                # Ignora linhas totalmente em branco
                if len(linha) == 0:
                    continue

                # O ficheiro alunos.csv tem de ter 3 colunas: codigo_aluno;nome;turma
                if len(linha) != 3:
                    print(f"Linha {num_linha} rejeitada (alunos.csv): formato inválido.")
                    rejeitados = rejeitados + 1
                    continue

        
                codigo_aluno = linha[0].strip()
                nome = linha[1].strip()
                turma = linha[2].strip()

                # Verifica se algum campo obrigatório está vazio
                if codigo_aluno == "" or nome == "" or turma == "":
                    print(f"Linha {num_linha} rejeitada (alunos.csv): campo obrigatório vazio.")
                    rejeitados = rejeitados + 1
                    continue

                # Verifica se nao tem dups
                duplicado = False
                for aluno_existente in lista_alunos:
                    if aluno_existente.get_codigo_aluno() == codigo_aluno:
                        duplicado = True
                        break

                if duplicado:
                    print(f"Linha {num_linha} rejeitada (alunos.csv): código duplicado ({codigo_aluno}).")
                    rejeitados = rejeitados + 1
                    continue

                # Se passou todas as validações, cria o objeto aluno e guarda 
                novo_aluno = Aluno(codigo_aluno, nome, turma)
                lista_alunos.append(novo_aluno)
                carregados = carregados + 1

        except FileNotFoundError:
            print(f"Erro: o ficheiro '{caminho}' não foi encontrado.")
            return None
        except Exception as erro:
            print(f"Erro ao ler '{caminho}': {erro}")
            return None

        print(f"alunos.csv -> Carregados: {carregados} | Rejeitados: {rejeitados}")
        return lista_alunos

    # Lê e valida o ficheiro atividades.csv
    def carregar_atividades(self):
        caminho = f"{self.pasta_dados}/atividades.csv"
        lista_atividades = []
        tipos_validos = ["quiz", "exercicio", "video", "leitura"]
        carregados = 0
        rejeitados = 0

        try:
            linhas = self.ler_linhas_csv(caminho)

            if len(linhas) == 0:
                print(f"Erro: o ficheiro '{caminho}' está vazio.")
                return None

            for i in range(1, len(linhas)):
                num_linha = i + 1
                linha = linhas[i]

                if len(linha) == 0:
                    continue

                # O ficheiro atividades.csv tem de ter 5 colunas:
                # codigo_atividade;titulo;tema;tipo;duracao_prevista_min
                if len(linha) != 5:
                    print(f"Linha {num_linha} rejeitada (atividades.csv): formato inválido.")
                    rejeitados = rejeitados + 1
                    continue

                codigo_atividade = linha[0].strip()
                titulo = linha[1].strip()
                tema = linha[2].strip()
                tipo = linha[3].strip()
                duracao_texto = linha[4].strip()

                if (
                    codigo_atividade == ""
                    or titulo == ""
                    or tema == ""
                    or tipo == ""
                    or duracao_texto == ""
                ):
                    print(f"Linha {num_linha} rejeitada (atividades.csv): campo obrigatório vazio.")
                    rejeitados = rejeitados + 1
                    continue

                if tipo not in tipos_validos:
                    print(f"Linha {num_linha} rejeitada (atividades.csv): tipo inválido ({tipo}).")
                    rejeitados = rejeitados + 1
                    continue

                try:
                    duracao_prevista_min = float(duracao_texto)
                except ValueError:
                    print(f"Linha {num_linha} rejeitada (atividades.csv): duração inválida ({duracao_texto}).")
                    rejeitados = rejeitados + 1
                    continue

                if duracao_prevista_min <= 0:
                    print(f"Linha {num_linha} rejeitada (atividades.csv): duração deve ser superior a zero.")
                    rejeitados = rejeitados + 1
                    continue

                duplicado = False
                for atividade_existente in lista_atividades:
                    if atividade_existente.get_codigo_atividade() == codigo_atividade:
                        duplicado = True
                        break

                if duplicado:
                    print(f"Linha {num_linha} rejeitada (atividades.csv): código duplicado ({codigo_atividade}).")
                    rejeitados = rejeitados + 1
                    continue

                nova_atividade = Atividade(
                    codigo_atividade,
                    titulo,
                    tema,
                    tipo,
                    duracao_prevista_min,
                )
                lista_atividades.append(nova_atividade)
                carregados = carregados + 1

        except FileNotFoundError:
            print(f"Erro: o ficheiro '{caminho}' não foi encontrado.")
            return None
        except Exception as erro:
            print(f"Erro ao ler '{caminho}': {erro}")
            return None

        print(f"atividades.csv -> Carregados: {carregados} | Rejeitados: {rejeitados}")
        return lista_atividades

    # Lê e valida o ficheiro resultados.csv
    def carregar_resultados(self, lista_alunos, lista_atividades):
        caminho = f"{self.pasta_dados}/resultados.csv"
        lista_resultados = []
        estados_validos = ["em_curso", "concluida"]
        carregados = 0
        rejeitados = 0

        try:
            linhas = self.ler_linhas_csv(caminho)

            if len(linhas) == 0:
                print(f"Erro: o ficheiro '{caminho}' está vazio.")
                return None

            for i in range(1, len(linhas)):
                num_linha = i + 1
                linha = linhas[i]

                if len(linha) == 0:
                    continue

                # O ficheiro resultados.csv tem de ter 5 colunas:
                # codigo_aluno;codigo_atividade;estado;classificacao;tempo_gasto_min
                if len(linha) != 5:
                    print(f"Linha {num_linha} rejeitada (resultados.csv): formato inválido.")
                    rejeitados = rejeitados + 1
                    continue

                codigo_aluno = linha[0].strip()
                codigo_atividade = linha[1].strip()
                estado = linha[2].strip()
                classificacao_texto = linha[3].strip()
                tempo_texto = linha[4].strip()

                # Todos os campos são obrigatorios menos classificacao
                if (
                    codigo_aluno == ""
                    or codigo_atividade == ""
                    or estado == ""
                    or tempo_texto == ""
                ):
                    print(f"Linha {num_linha} rejeitada (resultados.csv): campo obrigatório vazio.")
                    rejeitados = rejeitados + 1
                    continue

                if estado not in estados_validos:
                    print(f"Linha {num_linha} rejeitada (resultados.csv): estado inválido ({estado}).")
                    rejeitados = rejeitados + 1
                    continue

                aluno_existe = False
                for aluno in lista_alunos:
                    if aluno.get_codigo_aluno() == codigo_aluno:
                        aluno_existe = True
                        break

                if not aluno_existe:
                    print(f"Linha {num_linha} rejeitada (resultados.csv): aluno inexistente ({codigo_aluno}).")
                    rejeitados = rejeitados + 1
                    continue

                atividade_existe = False
                for atividade in lista_atividades:
                    if atividade.get_codigo_atividade() == codigo_atividade:
                        atividade_existe = True
                        break

                if not atividade_existe:
                    print(f"Linha {num_linha} rejeitada (resultados.csv): atividade inexistente ({codigo_atividade}).")
                    rejeitados = rejeitados + 1
                    continue

                duplicado = False
                for resultado_existente in lista_resultados:
                    if (
                        resultado_existente.get_codigo_aluno() == codigo_aluno
                        and resultado_existente.get_codigo_atividade() == codigo_atividade
                    ):
                        duplicado = True
                        break

                if duplicado:
                    print(f"Linha {num_linha} rejeitada (resultados.csv): resultado duplicado ({codigo_aluno}, {codigo_atividade}).")
                    rejeitados = rejeitados + 1
                    continue

                try:
                    tempo_gasto_min = float(tempo_texto)
                except ValueError:
                    print(f"Linha {num_linha} rejeitada (resultados.csv): tempo inválido ({tempo_texto}).")
                    rejeitados = rejeitados + 1
                    continue

                if tempo_gasto_min < 0:
                    print(f"Linha {num_linha} rejeitada (resultados.csv): tempo não pode ser negativo.")
                    rejeitados = rejeitados + 1
                    continue

                # Valida a classificação (vazia significa None e não zero)
                if classificacao_texto == "":
                    classificacao = None
                else:
                    if estado != "concluida":
                        print(f"Linha {num_linha} rejeitada (resultados.csv): atividade em curso não pode ter classificação.")
                        rejeitados = rejeitados + 1
                        continue

                    try:
                        classificacao = float(classificacao_texto)
                    except ValueError:
                        print(f"Linha {num_linha} rejeitada (resultados.csv): classificação inválida ({classificacao_texto}).")
                        rejeitados = rejeitados + 1
                        continue

                    if classificacao < 0 or classificacao > 100:
                        print(f"Linha {num_linha} rejeitada (resultados.csv): classificação fora do intervalo 0 a 100.")
                        rejeitados = rejeitados + 1
                        continue

                novo_resultado = Resultado(
                    codigo_aluno,
                    codigo_atividade,
                    estado,
                    classificacao,
                    tempo_gasto_min,
                )
                lista_resultados.append(novo_resultado)
                carregados = carregados + 1

        except FileNotFoundError:
            print(f"Erro: o ficheiro '{caminho}' não foi encontrado.")
            return None
        except Exception as erro:
            print(f"Erro ao ler '{caminho}': {erro}")
            return None

        print(f"resultados.csv -> Carregados: {carregados} | Rejeitados: {rejeitados}")
        return lista_resultados