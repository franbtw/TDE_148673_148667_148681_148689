from gestorDados import GestorDados
from meta import Meta

class Gestor:
    def __init__(self):
        # Listas de objetos
        self.lista_alunos = []
        self.lista_atividades = []
        self.lista_resultados = []
        self.lista_metas = []

        # trata da leitura e validação dos ficheiros do csv.
        self.gestor_dados = GestorDados()

        # ver se os ficheiros carregaram bem!
        self.dados_carregados = False

    # Carregaros três ficheiros CSV
    def carregar_datasets(self):

        
        novos_alunos = self.gestor_dados.carregar_alunos()
        if novos_alunos is None:
            print("Carregamento cancelado. Os dados anteriores foram mantidos.")
            return

        novas_atividades = self.gestor_dados.carregar_atividades()
        if novas_atividades is None:
            print("Carregamento cancelado. Os dados anteriores foram mantidos.")
            return

        novos_resultados = self.gestor_dados.carregar_resultados(novos_alunos, novas_atividades)
        if novos_resultados is None:
            print("Carregamento cancelado. Os dados anteriores foram mantidos.")
            return

        # dar replace aos dados anteriores sem duplicar
        self.lista_alunos = novos_alunos
        self.lista_atividades = novas_atividades
        self.lista_resultados = novos_resultados
        self.dados_carregados = True
        print("Datasets carregados com sucesso.")

    # Listar alunos/filtrar por turma, por ordem alfabética do nome
    def listar_alunos(self):
        if not self.dados_carregados:
            print("Erro: é necessário carregar os datasets primeiro (opção 1).")
            return

        while True:
            print("\nLISTAR ALUNOS")
            print("1 - Todos os alunos")
            print("2 - Filtrar por turma")
            print("0 - Voltar ao menu principal")

            opcao = input("\nEscolha uma opção: ").strip()

            if opcao == "0":
                return

            elif opcao == "1":
                # Cria uma nova lista para não alterar a ordem original
                alunos_a_listar = []
                for aluno in self.lista_alunos:
                    alunos_a_listar.append(aluno)

            elif opcao == "2":
                # Recolhe as turmas existentes sem repetir
                turmas = []
                for aluno in self.lista_alunos:
                    if aluno.get_turma() not in turmas:
                        turmas.append(aluno.get_turma())

                if len(turmas) == 0:
                    print("Não existem turmas disponíveis.")
                    input("\nPrima Enter para voltar à listagem: ")
                    continue

                turmas.sort()
                print("\nTurmas disponíveis:", ", ".join(turmas))
                turma_escolhida = input("Turma selecionada: ").strip()

                # Filtra os alunos cuja turma coincide (ignora capslock)
                alunos_a_listar = []
                for aluno in self.lista_alunos:
                    if aluno.get_turma().lower() == turma_escolhida.lower():
                        alunos_a_listar.append(aluno)

            else:
                print("Opção inválida. Tente novamente.")
                continue

            if len(alunos_a_listar) == 0:
                print("\nNenhum aluno encontrado.")
            else:
                # Ordena por ordem alfabética do nome
                for i in range(len(alunos_a_listar)):
                    for j in range(i + 1, len(alunos_a_listar)):
                        if alunos_a_listar[j].get_nome().lower() < alunos_a_listar[i].get_nome().lower():
                            temp = alunos_a_listar[i]
                            alunos_a_listar[i] = alunos_a_listar[j]
                            alunos_a_listar[j] = temp

                # :<10 e :<30  para alinhar o texto à esquerda 
                print(f"\n{'CÓDIGO':<10} {'NOME':<30} {'TURMA'}")
                for aluno in alunos_a_listar:
                    print(f"{aluno.get_codigo_aluno():<10} {aluno.get_nome():<30} {aluno.get_turma()}")

                print(f"\nTotal de alunos listados: {len(alunos_a_listar)}")

            input("\nPrima Enter para voltar à listagem: ")

    # Calcula os três indicadores de um aluno (sem arredondar)
    # Devolve: (taxa_conclusao, classificacao_media, tempo_total)
    def calcular_indicadores(self, codigo_aluno):
        num_total_atividades = len(self.lista_atividades)
        num_concluidas = 0
        soma_classificacoes = 0.0
        num_classificacoes = 0
        tempo_total = 0.0

        for resultado in self.lista_resultados:
            if resultado.get_codigo_aluno() == codigo_aluno:
                # Soma o tempo de todos os registos do aluno (incluindo em_curso)
                tempo_total = tempo_total + resultado.get_tempo_gasto_min()

                if resultado.get_estado() == "concluida":
                    num_concluidas = num_concluidas + 1

                    # Só conta classificações preenchida
                    if resultado.get_classificacao() is not None:
                        soma_classificacoes = soma_classificacoes + resultado.get_classificacao()
                        num_classificacoes = num_classificacoes + 1

        # sem divisao por zero quando não atividades carregadas
        if num_total_atividades == 0:
            taxa_conclusao = None
        else:
            taxa_conclusao = (num_concluidas / num_total_atividades) * 100

        # sem divisao por zero quando não  classificacoes validas
        if num_classificacoes == 0:
            classificacao_media = None
        else:
            classificacao_media = soma_classificacoes / num_classificacoes

        return taxa_conclusao, classificacao_media, tempo_total

    # Consultar identificacao, atividades e indicadores de um aluno
    def consultar_aluno(self):
        if not self.dados_carregados:
            print("Erro: é necessário carregar os datasets primeiro (opção 1).")
            return

        codigo_aluno = input("\nCódigo do aluno: ").strip()

        # Procura o aluno pelo código na lista 
        aluno_encontrado = None
        for aluno in self.lista_alunos:
            if aluno.get_codigo_aluno() == codigo_aluno:
                aluno_encontrado = aluno
                break

        if aluno_encontrado is None:
            print(f"Erro: não existe nenhum aluno com o código '{codigo_aluno}'.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        print("\nCONSULTAR ALUNO")
        print(f"\nCódigo: {aluno_encontrado.get_codigo_aluno()}")
        print(f"Nome: {aluno_encontrado.get_nome()} | Turma: {aluno_encontrado.get_turma()}")

        if len(self.lista_atividades) == 0:
            print("\nNão existem atividades carregadas.")
        else:
            print(f"\n{'ATIVIDADE':<38} {'ESTADO':<14} {'NOTA':>6} {'TEMPO (min)':>12}")
            for atividade in self.lista_atividades:
                # Procura se o aluno tem registo nesta atividade
                resultado_encontrado = None
                for resultado in self.lista_resultados:
                    if (
                        resultado.get_codigo_aluno() == codigo_aluno
                        and resultado.get_codigo_atividade() == atividade.get_codigo_atividade()
                    ):
                        resultado_encontrado = resultado
                        break

                descricao = f"{atividade.get_codigo_atividade()} {atividade.get_titulo()}"

                if resultado_encontrado is None:
                    estado_texto = "não iniciada"
                    nota_texto = "-"
                    tempo_texto = "-"
                else:
                    estado_texto = resultado_encontrado.get_estado()
                    if resultado_encontrado.get_classificacao() is None:
                        nota_texto = "-"
                    else:
                        nota_texto = f"{resultado_encontrado.get_classificacao():.2f}"
                    tempo_texto = f"{resultado_encontrado.get_tempo_gasto_min():.2f}"

                print(f"{descricao:<38} {estado_texto:<14} {nota_texto:>6} {tempo_texto:>12}")


        taxa_conclusao, classificacao_media, tempo_total = self.calcular_indicadores(codigo_aluno)

        print("\nINDICADORES")
        if taxa_conclusao is None:
            print("Taxa de conclusão: sem dados")
        else:
            print(f"Taxa de conclusão: {taxa_conclusao:.2f}%")

        if classificacao_media is None:
            print("Classificação média: sem dados")
        else:
            print(f"Classificação média: {classificacao_media:.2f} (0 a 100)")

        print(f"Tempo total de participação: {tempo_total:.2f} min")
        print("\n- significa sem classificação ou sem registo de tempo.")
        input("\nPrima Enter para voltar ao menu principal: ")

    #  Comparar os indicadores entre dois alunos diferentes
    def comparar_alunos(self):
        if not self.dados_carregados:
            print("Erro: é necessário carregar os datasets primeiro (opção 1).")
            return

        print("\nCOMPARAR ALUNOS")
        codigo1 = input("Código do 1.º aluno: ").strip()
        codigo2 = input("Código do 2.º aluno: ").strip()

        if codigo1 == codigo2:
            print("Erro: deve selecionar dois alunos distintos.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        aluno1 = None
        for aluno in self.lista_alunos:
            if aluno.get_codigo_aluno() == codigo1:
                aluno1 = aluno
                break

        if aluno1 is None:
            print(f"Erro: não existe nenhum aluno com o código '{codigo1}'.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        aluno2 = None
        for aluno in self.lista_alunos:
            if aluno.get_codigo_aluno() == codigo2:
                aluno2 = aluno
                break

        if aluno2 is None:
            print(f"Erro: não existe nenhum aluno com o código '{codigo2}'.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        taxa1, media1, tempo1 = self.calcular_indicadores(codigo1)
        taxa2, media2, tempo2 = self.calcular_indicadores(codigo2)

        print(f"\nAluno 1: {aluno1.get_codigo_aluno()} - {aluno1.get_nome()} ({aluno1.get_turma()})")
        print(f"Aluno 2: {aluno2.get_codigo_aluno()} - {aluno2.get_nome()} ({aluno2.get_turma()})")

        # 1) Taxa de conclusao (comparada antes de arredondar)
        print("\nTaxa de conclusão:")
        print(f"  {aluno1.get_nome()}: {'sem dados' if taxa1 is None else f'{taxa1:.2f}%'}")
        print(f"  {aluno2.get_nome()}: {'sem dados' if taxa2 is None else f'{taxa2:.2f}%'}")
        if taxa1 is None or taxa2 is None:
            print("  Resultado: sem dados (não comparável).")
        elif taxa1 > taxa2:
            print(f"  Maior valor: {aluno1.get_nome()}")
        elif taxa2 > taxa1:
            print(f"  Maior valor: {aluno2.get_nome()}")
        else:
            print("  Resultado: igualdade.")

        # 2) Classificação media 
        print("\nClassificação média:")
        print(f"  {aluno1.get_nome()}: {'sem dados' if media1 is None else f'{media1:.2f} (0 a 100)'}")
        print(f"  {aluno2.get_nome()}: {'sem dados' if media2 is None else f'{media2:.2f} (0 a 100)'}")
        if media1 is None or media2 is None:
            print("  Resultado: sem dados (não comparável).")
        elif media1 > media2:
            print(f"  Maior valor: {aluno1.get_nome()}")
        elif media2 > media1:
            print(f"  Maior valor: {aluno2.get_nome()}")
        else:
            print("  Resultado: igualdade.")

        # 3) Tempo total de participação 
        print("\nTempo total de participação:")
        print(f"  {aluno1.get_nome()}: {tempo1:.2f} min")
        print(f"  {aluno2.get_nome()}: {tempo2:.2f} min")
        if tempo1 > tempo2:
            print(f"  Maior valor: {aluno1.get_nome()}")
        elif tempo2 > tempo1:
            print(f"  Maior valor: {aluno2.get_nome()}")
        else:
            print("  Resultado: igualdade.")

        input("\nPrima Enter para voltar ao menu principal: ")

     # Criar nova meta de aprendizagem
    def criar_meta(self):
        print("\nCRIAR META DE APRENDIZAGEM")
        indicadores_validos = ["taxa_conclusao", "classificacao_media", "tempo_total"]
        relacoes_validas = [">", "<", "==", ">=", "<="]

        codigo_meta = input("Código da meta: ").strip()
        if codigo_meta == "":
            print("Erro: o código da meta não pode estar vazio.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        # Verifica se já existe uma meta com o mesmo código
        for meta_existente in self.lista_metas:
            if meta_existente.get_codigo_meta() == codigo_meta:
                print(f"Erro: já existe uma meta com o código '{codigo_meta}'.")
                input("\nPrima Enter para voltar ao menu principal: ")
                return

        nome = input("Nome da meta: ").strip()
        if nome == "":
            print("Erro: o nome da meta não pode estar vazio.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        indicador = input("Indicador (taxa_conclusao, classificacao_media, tempo_total): ").strip()
        if indicador not in indicadores_validos:
            print("Erro: indicador inválido.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        relacao = input("Relação (>, <, ==, >=, <=): ").strip()
        if relacao not in relacoes_validas:
            print("Erro: relação inválida.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        valor_texto = input("Valor objetivo: ").strip()
        try:
            valor_objetivo = float(valor_texto)
        except ValueError:
            print("Erro: o valor objetivo tem de ser numérico (use ponto decimal).")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        # Valida o intervalo conforme o indicador escolhido
        if indicador == "taxa_conclusao" or indicador == "classificacao_media":
            if valor_objetivo < 0 or valor_objetivo > 100:
                print("Erro: para este indicador, o valor objetivo deve estar entre 0 e 100.")
                input("\nPrima Enter para voltar ao menu principal: ")
                return
        else:
            if valor_objetivo < 0:
                print("Erro: para o tempo total, o valor objetivo não pode ser negativo.")
                input("\nPrima Enter para voltar ao menu principal: ")
                return

        nova_meta = Meta(codigo_meta, nome, indicador, valor_objetivo, relacao)
        self.lista_metas.append(nova_meta)
        print("\nMeta criada com sucesso.")
        input("\nPrima Enter para voltar ao menu principal: ")

    # Listar todas as metas pela ordem de criação
    def listar_metas(self):
        print("\nLISTAR METAS")
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
        else:
            # Chama o método __str__ de cada meta
            for meta in self.lista_metas:
                print(meta)

        input("\nPrima Enter para voltar ao menu principal: ")

    # Editar uma meta existente
    def editar_meta(self):
        print("\nEDITAR META")
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        codigo_meta = input("Código da meta a editar: ").strip()

        meta_encontrada = None
        for meta in self.lista_metas:
            if meta.get_codigo_meta() == codigo_meta:
                meta_encontrada = meta
                break

        if meta_encontrada is None:
            print(f"Erro: não existe nenhuma meta com o código '{codigo_meta}'.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        print(f"Meta atual: {meta_encontrada}")

        indicadores_validos = ["taxa_conclusao", "classificacao_media", "tempo_total"]
        relacoes_validas = [">", "<", "==", ">=", "<="]

        # Pede e valida todos os novos campos antes de alterar o objeto
        novo_nome = input("Novo nome: ").strip()
        if novo_nome == "":
            print("Erro: o nome da meta não pode estar vazio.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        novo_indicador = input("Novo indicador (taxa_conclusao, classificacao_media, tempo_total): ").strip()
        if novo_indicador not in indicadores_validos:
            print("Erro: indicador inválido.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        nova_relacao = input("Nova relação (>, <, ==, >=, <=): ").strip()
        if nova_relacao not in relacoes_validas:
            print("Erro: relação inválida.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        novo_valor_texto = input("Novo valor objetivo: ").strip()
        try:
            novo_valor = float(novo_valor_texto)
        except ValueError:
            print("Erro: o valor objetivo tem de ser numérico (use ponto decimal).")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        if novo_indicador == "taxa_conclusao" or novo_indicador == "classificacao_media":
            if novo_valor < 0 or novo_valor > 100:
                print("Erro: para este indicador, o valor objetivo deve estar entre 0 e 100.")
                input("\nPrima Enter para voltar ao menu principal: ")
                return
        else:
            if novo_valor < 0:
                print("Erro: para o tempo total, o valor objetivo não pode ser negativo.")
                input("\nPrima Enter para voltar ao menu principal: ")
                return

        # Só altera os atributos depois de todas as validações passarem
        meta_encontrada.set_nome(novo_nome)
        meta_encontrada.set_indicador(novo_indicador)
        meta_encontrada.set_relacao(nova_relacao)
        meta_encontrada.set_valor_objetivo(novo_valor)

        print("\nMeta atualizada com sucesso.")
        input("\nPrima Enter para voltar ao menu principal: ")

    #  Apagar uma meta pelo código e mostrar o resto
    def apagar_meta(self):
        print("\nAPAGAR META")
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        codigo_meta = input("Código da meta a apagar: ").strip()

        meta_encontrada = None
        for meta in self.lista_metas:
            if meta.get_codigo_meta() == codigo_meta:
                meta_encontrada = meta
                break

        if meta_encontrada is None:
            print(f"Erro: não existe nenhuma meta com o código '{codigo_meta}'.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        self.lista_metas.remove(meta_encontrada)
        print(f"\nMeta '{codigo_meta}' apagada com sucesso.")

        print("\nMetas restantes:")
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
        else:
            for meta in self.lista_metas:
                print(meta)

        input("\nPrima Enter para voltar ao menu principal: ")

    #  Visualizar os alunos que cumprem uma meta selecionada
    def visualizar_alunos_cumprem_meta(self):
        if not self.dados_carregados:
            print("Erro: é necessário carregar os datasets primeiro (opção 1).")
            return

        print("\nALUNOS QUE CUMPREM UMA META")
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        codigo_meta = input("Código da meta: ").strip()

        meta_encontrada = None
        for meta in self.lista_metas:
            if meta.get_codigo_meta() == codigo_meta:
                meta_encontrada = meta
                break

        if meta_encontrada is None:
            print(f"Erro: não existe nenhuma meta com o código '{codigo_meta}'.")
            input("\nPrima Enter para voltar ao menu principal: ")
            return

        indicador = meta_encontrada.get_indicador()
        if indicador == "taxa_conclusao":
            unidade = "%"
        elif indicador == "classificacao_media":
            unidade = "pontos"
        else:
            unidade = "min"

        alunos_cumprem = []
        sem_dados = 0

        for aluno in self.lista_alunos:
            # Reutiliza o calculo dos indicadores 
            taxa, media, tempo = self.calcular_indicadores(aluno.get_codigo_aluno())

            if indicador == "taxa_conclusao":
                valor = taxa
            elif indicador == "classificacao_media":
                valor = media
            else:
                valor = tempo

            # Alunos sem dados no indicador não são avaliados
            if valor is None:
                sem_dados = sem_dados + 1
                continue

            # Avalia antes de arredondar usando o método da classe Meta
            if meta_encontrada.cumprida(valor):
                alunos_cumprem.append((aluno, valor))

        print(f"\nALUNOS QUE CUMPREM A META {meta_encontrada.get_codigo_meta()}")
        print(f"Condição: {indicador} {meta_encontrada.get_relacao()} {meta_encontrada.get_valor_objetivo()} {unidade}")

        if len(alunos_cumprem) == 0:
            print("\nNenhum aluno cumpre esta meta.")
        else:
            print(f"\n{'CÓDIGO':<10} {'NOME':<30} {'TURMA':<10} {'VALOR'}")
            for aluno, valor in alunos_cumprem:
                if unidade == "%":
                    valor_texto = f"{valor:.2f}%"
                else:
                    valor_texto = f"{valor:.2f} {unidade}"
                print(f"{aluno.get_codigo_aluno():<10} {aluno.get_nome():<30} {aluno.get_turma():<10} {valor_texto}")

            print(f"\nTotal de alunos que cumprem: {len(alunos_cumprem)}")

        print(f"Alunos sem dados no indicador: {sem_dados}")
        input("\nPrima Enter para voltar ao menu principal: ")